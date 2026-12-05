import Target_964e680f36f495507cb222fec8530b9c55d4ab6d3f5df7822825d4d76f42d546
import Mitty_ea7323be3bb1212a21d8c460979055dd643341d4d1bdd1eb938de86439d21783
set_option autoImplicit false
theorem Mitty_964e680f36f495507cb222fec8530b9c55d4ab6d3f5df7822825d4d76f42d546.result : Target_964e680f36f495507cb222fec8530b9c55d4ab6d3f5df7822825d4d76f42d546.goal := by
  intro M a Q p T r0 rl hl hmax
  exact «IsLocalMax».«hasDerivAt_eq_zero» ( «IsMaxOn».«isLocalMax» ( «Iff».«mpr» «isMaxOn_iff» «hmax» ) ( «Ioi_mem_nhds» «hl» ) ) ( «Mitty_ea7323be3bb1212a21d8c460979055dd643341d4d1bdd1eb938de86439d21783».«result» «M» «a» «Q» «p» «T» «r0» )
