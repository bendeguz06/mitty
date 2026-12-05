import Target_4e0556e378aff69f1f112acba5e4d1a6989c4d5754a067f727a98132a0707a5e
import Mitty_7fbce7493033f6034590ebf147bfb167ae9d95f0541242293bf3e0a3c63f8d72
set_option autoImplicit false
theorem Mitty_4e0556e378aff69f1f112acba5e4d1a6989c4d5754a067f727a98132a0707a5e.result : Target_4e0556e378aff69f1f112acba5e4d1a6989c4d5754a067f727a98132a0707a5e.goal := by
  intro M a Q r T p hr
  constructor
  intro h
  exact «Iff».«mp» «neg_eq_zero» ( «Or».«resolve_right» ( «Iff».«mp» «div_eq_zero_iff» ( «Eq».«trans» ( «Eq».«symm» ( «Mitty_7fbce7493033f6034590ebf147bfb167ae9d95f0541242293bf3e0a3c63f8d72».«result» «M» «a» «Q» «r» «T» «p» «hr» ) ) «h» ) ) ( «pow_ne_zero» 2 «hr» ) )
  intro h
  exact «Eq».«trans» ( «Mitty_7fbce7493033f6034590ebf147bfb167ae9d95f0541242293bf3e0a3c63f8d72».«result» «M» «a» «Q» «r» «T» «p» «hr» ) ( «Iff».«mpr» «div_eq_zero_iff» ( «Or».«inl» ( «Iff».«mpr» «neg_eq_zero» «h» ) ) )
