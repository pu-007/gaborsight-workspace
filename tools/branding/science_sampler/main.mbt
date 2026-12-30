///|
/// Emit high-resolution linear-light samples from the public Science Gabor API.
/// The sampler is copied into a temporary checkout of the fixed Science source
/// commit by tools/branding/regenerate_assets.py; it is not part of Science.
fn main {
  let background = @photometry.LinearLight::new(0.5)
  let specs : Array[(String, Double, Double, Double, Double, Double, Double)] = [
    ("science-gabor-2cpd-0deg", 2.0, 0.0, 0.0, 0.5, 0.25, 0.4),
    ("science-gabor-4cpd-90deg", 4.0, 90.0, 0.0, 0.34, 0.22, 0.4),
    ("science-gabor-2p5cpd-30deg", 2.5, 30.0, 60.0, 0.42, 0.24, 0.4),
  ]
  let size = 481
  let extent = 1.6
  for spec in specs {
    let (name, frequency_cpd, direction_deg, phase_deg, sigma_u_deg, sigma_v_deg, contrast) = spec
    let patch = @stimulus.Gabor::new(
      frequency_cpd~,
      sigma_u_deg~,
      sigma_v_deg~,
      direction_deg~,
      phase_deg~,
      background~,
      contrast~,
    )
    for row in 0..<size {
      let y_deg = extent - row.to_double() * (2.0 * extent) / (size - 1).to_double()
      let line = StringBuilder()
      line.write_string(name)
      for column in 0..<size {
        let x_deg = -extent + column.to_double() * (2.0 * extent) / (size - 1).to_double()
        let light = patch.sample(x_deg~, y_deg~)
        line.write_string(" \{light.value}")
      }
      println(line.to_string())
    }
  }
}
