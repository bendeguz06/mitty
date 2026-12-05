import Target_8a5eb2c7d70b6b8e2a5bfe8dd48b33343d292f120a81523626649f6a6c1ac204
set_option autoImplicit false
theorem Mitty_8a5eb2c7d70b6b8e2a5bfe8dd48b33343d292f120a81523626649f6a6c1ac204.result : Target_8a5eb2c7d70b6b8e2a5bfe8dd48b33343d292f120a81523626649f6a6c1ac204.goal := by
  intro M a Q r p T1 hT1 h0 h1
  apply «Exists».«elim» ( «intermediate_value_Ioo» «hT1» ( «Continuous».«continuousOn» ( «Continuous».«sub» ( «Continuous».«mul» «continuous_const» ( «Continuous».«sub» ( «Continuous».«pow» «continuous_id» 2 ) «continuous_const» ) ) ( «Continuous».«mul» «continuous_const» ( «Continuous».«pow» ( «Continuous».«sub» «continuous_id» «continuous_const» ) 2 ) ) ) ) ( «And».«intro» «h0» «h1» ) )
  intro c hc
  exact «Exists».«intro» «c» ( «And».«intro» ( «And».«left» ( «And».«left» «hc» ) ) ( «And».«intro» ( «And».«right» ( «And».«left» «hc» ) ) ( «And».«right» «hc» ) ) )
