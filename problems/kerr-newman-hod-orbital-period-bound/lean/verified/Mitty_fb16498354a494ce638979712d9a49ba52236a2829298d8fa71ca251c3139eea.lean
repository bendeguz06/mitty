import Target_fb16498354a494ce638979712d9a49ba52236a2829298d8fa71ca251c3139eea
import Mitty_716d66e6df31dc7ac426b13d44ba30156066a3efebae2ff47834dbce485ae430
import Mitty_e90459b3b8d569414df307f646af42ce11ceac7ac0708d503903f7faa553a6ed
set_option autoImplicit false
theorem Mitty_fb16498354a494ce638979712d9a49ba52236a2829298d8fa71ca251c3139eea.result : Target_fb16498354a494ce638979712d9a49ba52236a2829298d8fa71ca251c3139eea.goal := by
  intro M a Q r hM hQ hr
  apply «lt_of_eq_of_lt'» ( «Eq».«symm» ( «Mitty_716d66e6df31dc7ac426b13d44ba30156066a3efebae2ff47834dbce485ae430».«result» «M» «a» «Q» «r» ( «ne_of_gt» ( «lt_trans» «hM» «hr» ) ) ) )
  exact «div_pos» ( «mul_pos» ( «mul_pos» «four_pos» ( «pow_pos» «Real».«pi_pos» 2 ) ) ( «Mitty_e90459b3b8d569414df307f646af42ce11ceac7ac0708d503903f7faa553a6ed».«result» «M» «a» «Q» «r» «hM» «hQ» «hr» ) ) ( «pow_pos» ( «lt_trans» «hM» «hr» ) 2 )
