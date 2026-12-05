import Target_8e33b8b6c4a3925c964e768adbc6150bdc0cf893f5e9613743e47dc25e6dc44a
import Mitty_2ea8675b853dd70abf2b3eebdf5ff4e6ffa7f8921f21c2754799be6f5bbe1715
import Mitty_3697a26674d5ad7d3baa722173e47951b2523f980398974e59621dbf257f314e
set_option autoImplicit false
theorem Mitty_8e33b8b6c4a3925c964e768adbc6150bdc0cf893f5e9613743e47dc25e6dc44a.result : Target_8e33b8b6c4a3925c964e768adbc6150bdc0cf893f5e9613743e47dc25e6dc44a.goal := by
  intro A B C c T h h0 h1 hW hV
  apply «le_of_eq_of_le» ( «Mitty_3697a26674d5ad7d3baa722173e47951b2523f980398974e59621dbf257f314e».«result» «A» «B» «C» «c» «T» «h» )
  exact «mul_nonpos_of_nonneg_of_nonpos» ( «sub_nonneg».«mpr» ( «le_of_lt» «h1» ) ) ( «Mitty_2ea8675b853dd70abf2b3eebdf5ff4e6ffa7f8921f21c2754799be6f5bbe1715».«result» «A» «B» «c» «T» «h0» ( «le_of_lt» «h1» ) «hW» «hV» )
