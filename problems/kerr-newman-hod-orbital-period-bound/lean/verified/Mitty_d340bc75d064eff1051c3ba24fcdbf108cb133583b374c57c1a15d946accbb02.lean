import Target_d340bc75d064eff1051c3ba24fcdbf108cb133583b374c57c1a15d946accbb02
import Mitty_204c8dcdada0399abae530067bc4ec6b055a50152f89c414f6a314c3d19ff27f
import Mitty_8a5eb2c7d70b6b8e2a5bfe8dd48b33343d292f120a81523626649f6a6c1ac204
set_option autoImplicit false
theorem Mitty_d340bc75d064eff1051c3ba24fcdbf108cb133583b374c57c1a15d946accbb02.result : Target_d340bc75d064eff1051c3ba24fcdbf108cb133583b374c57c1a15d946accbb02.goal := by
  intro M a Q p T0 hM hp hK hT0 hmin r hr
  apply «le_of_not_gt»
  intro hpos
  apply «Exists».«elim» ( «Mitty_8a5eb2c7d70b6b8e2a5bfe8dd48b33343d292f120a81523626649f6a6c1ac204».«result» «M» «a» «Q» «r» «p» «T0» ( «le_of_lt» «hT0» ) ( «Mitty_204c8dcdada0399abae530067bc4ec6b055a50152f89c414f6a314c3d19ff27f».«result» «M» «a» «Q» «r» «p» «hM» «hp» ( «le_trans» ( «le_add_of_nonneg_left» ( «sq_nonneg» «a» ) ) «hK» ) ( «le_trans» ( «le_add_of_nonneg_right» ( «Real».«sqrt_nonneg» ( «HSub».«hSub» ( «HSub».«hSub» ( «HPow».«hPow» «M» 2 ) ( «HPow».«hPow» «a» 2 ) ) ( «HPow».«hPow» «Q» 2 ) ) ) ) «hr» ) ) «hpos» )
  intro T hT
  exact «absurd» ( «hmin» «r» «T» «hr» ( «And».«left» «hT» ) ( «le_of_eq» ( «Eq».«symm» ( «And».«right» ( «And».«right» «hT» ) ) ) ) ) ( «not_le_of_gt» ( «And».«left» ( «And».«right» «hT» ) ) )
