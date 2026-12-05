import Target_38020de725bf3ae4f11f2b0f6e8f05498e916a78faf2d899e988846a70542ab1
set_option autoImplicit false
theorem Mitty_38020de725bf3ae4f11f2b0f6e8f05498e916a78faf2d899e988846a70542ab1.result : Target_38020de725bf3ae4f11f2b0f6e8f05498e916a78faf2d899e988846a70542ab1.goal := by
  intro S1 S2 t0 t1 h1 h2 h3 h4 h5
  exact «lt_of_le_of_lt» ( «csInf_le» ( «Exists».«intro» 0 «h3» ) «h4» ) ( «lt_of_lt_of_le» «h5» ( «le_csInf» «h1» «h2» ) )
