import Target_e107637f3fef67a6ba8c9def0fdc5eceafed37e7e32bfc2e90a2bf17050519f4
set_option autoImplicit false
theorem Mitty_e107637f3fef67a6ba8c9def0fdc5eceafed37e7e32bfc2e90a2bf17050519f4.result : Target_e107637f3fef67a6ba8c9def0fdc5eceafed37e7e32bfc2e90a2bf17050519f4.goal := by
  intro M a Q p r1 R T1 hex
  apply «Exists».«elim» «hex»
  intro r hr
  apply «Exists».«elim» «hr»
  intro T hT
  apply «Exists».«elim» ( «IsCompact».«exists_isMinOn» ( «IsCompact».«inter_right» ( «IsCompact».«prod» «isCompact_Icc» «isCompact_Icc» ) ( «isClosed_le» «continuous_const» ( «Continuous».«sub» ( «Continuous».«mul» ( «Continuous».«pow» «continuous_fst» 2 ) ( «Continuous».«sub» ( «Continuous».«pow» «continuous_snd» 2 ) ( «Continuous».«mul» «continuous_const» ( «Continuous».«add» ( «Continuous».«pow» «continuous_fst» 2 ) «continuous_const» ) ) ) ) ( «Continuous».«mul» ( «Continuous».«sub» ( «Continuous».«mul» «continuous_const» «continuous_fst» ) «continuous_const» ) ( «Continuous».«pow» ( «Continuous».«sub» «continuous_snd» «continuous_const» ) 2 ) ) ) ) ) ( «Exists».«intro» ( «Prod».«mk» «r» «T» ) ( «And».«intro» ( «And».«intro» ( «And».«intro» ( «And».«left» «hT» ) ( «And».«left» ( «And».«right» «hT» ) ) ) ( «And».«intro» ( «And».«left» ( «And».«right» ( «And».«right» «hT» ) ) ) ( «And».«left» ( «And».«right» ( «And».«right» ( «And».«right» «hT» ) ) ) ) ) ) ( «And».«right» ( «And».«right» ( «And».«right» ( «And».«right» «hT» ) ) ) ) ) ) ( «Continuous».«continuousOn» «continuous_snd» ) )
  intro z hz
  apply «Exists».«intro» ( «Prod».«fst» «z» )
  apply «Exists».«intro» ( «Prod».«snd» «z» )
  apply «And».«intro»
  exact «And».«left» ( «And».«left» ( «And».«left» ( «And».«left» «hz» ) ) )
  apply «And».«intro»
  exact «And».«right» ( «And».«left» ( «And».«left» ( «And».«left» «hz» ) ) )
  apply «And».«intro»
  exact «And».«left» ( «And».«right» ( «And».«left» ( «And».«left» «hz» ) ) )
  apply «And».«intro»
  exact «And».«right» ( «And».«right» ( «And».«left» ( «And».«left» «hz» ) ) )
  apply «And».«intro»
  exact «And».«right» ( «And».«left» «hz» )
  intro r2 T2 h1 h2 h3 h4 h5
  exact «Iff».«mp» «isMinOn_iff» ( «And».«right» «hz» ) ( «Prod».«mk» «r2» «T2» ) ( «And».«intro» ( «And».«intro» ( «And».«intro» «h1» «h2» ) ( «And».«intro» «h3» «h4» ) ) «h5» )
