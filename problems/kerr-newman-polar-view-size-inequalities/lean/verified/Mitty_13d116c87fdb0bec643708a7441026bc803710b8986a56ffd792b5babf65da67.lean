import Target_13d116c87fdb0bec643708a7441026bc803710b8986a56ffd792b5babf65da67
import Mitty_5a0f482db3d371b45f006becbac95c139c30b915d694ac5a3d0caa0c585ed7d4
import Mitty_512d9769dbba6048655fa914d9bf29a6c99db02cfbfed2746b24b6dea73bd66d
set_option autoImplicit false
theorem Mitty_13d116c87fdb0bec643708a7441026bc803710b8986a56ffd792b5babf65da67.result : Target_13d116c87fdb0bec643708a7441026bc803710b8986a56ffd792b5babf65da67.goal := by
  intro m a q hm hdom
  apply «Exists».«elim» ( «Mitty_5a0f482db3d371b45f006becbac95c139c30b915d694ac5a3d0caa0c585ed7d4».«result» «m» «a» «q» «hm» «hdom» )
  intro r hr
  apply «Exists».«intro» «r»
  apply «And».«intro»
  exact «And».«right» ( «And».«right» «hr» )
  intro s hs
  apply «le_of_not_gt»
  intro hgt
  exact «ne_of_lt» ( «Mitty_512d9769dbba6048655fa914d9bf29a6c99db02cfbfed2746b24b6dea73bd66d».«result» «m» «a» «q» «r» «s» «hm» ( «And».«left» «hr» ) «hgt» ) ( «Eq».«trans» ( «And».«right» ( «And».«right» «hr» ) ) ( «Eq».«symm» «hs» ) )
