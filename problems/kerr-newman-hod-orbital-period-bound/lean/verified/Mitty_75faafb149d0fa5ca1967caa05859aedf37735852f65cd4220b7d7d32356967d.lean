import Target_75faafb149d0fa5ca1967caa05859aedf37735852f65cd4220b7d7d32356967d
import Mitty_1c11d3bca464425e3e7a5641bec6b4b279d9a7c7a21ac4ab59efe439c12d7c0b
import Mitty_2cd8625569556d56c689d348b927d733bc618686a399b70c20ab7a5110560dea
import Mitty_6eaea6643dcf3181c00b4c0a36ddb5fd909db8fe38d1bb620e97c5ed0e68a985
import Mitty_8e33b8b6c4a3925c964e768adbc6150bdc0cf893f5e9613743e47dc25e6dc44a
import Mitty_fb16498354a494ce638979712d9a49ba52236a2829298d8fa71ca251c3139eea
set_option autoImplicit false
theorem Mitty_75faafb149d0fa5ca1967caa05859aedf37735852f65cd4220b7d7d32356967d.result : Target_75faafb149d0fa5ca1967caa05859aedf37735852f65cd4220b7d7d32356967d.goal := by
  intro M a Q hM ha hQ r hr T hT hroot
  apply «le_of_not_gt»
  intro hlt
  apply «not_le_of_gt» ( «Mitty_fb16498354a494ce638979712d9a49ba52236a2829298d8fa71ca251c3139eea».«result» «M» «a» «Q» «r» «hM» «hQ» ( «And».«left» ( «Mitty_6eaea6643dcf3181c00b4c0a36ddb5fd909db8fe38d1bb620e97c5ed0e68a985».«result» «M» «a» «Q» «r» «hM» «ha» «hQ» «hr» ) ) )
  apply «Mitty_8e33b8b6c4a3925c964e768adbc6150bdc0cf893f5e9613743e47dc25e6dc44a».«result»
  exact «hroot»
  exact «le_of_lt» «hT»
  exact «hlt»
  exact «Mitty_2cd8625569556d56c689d348b927d733bc618686a399b70c20ab7a5110560dea».«result» «M» «a» «Q» «r» «hM» «ha» ( «And».«right» ( «And».«right» ( «Mitty_6eaea6643dcf3181c00b4c0a36ddb5fd909db8fe38d1bb620e97c5ed0e68a985».«result» «M» «a» «Q» «r» «hM» «ha» «hQ» «hr» ) ) ) ( «And».«left» ( «Mitty_6eaea6643dcf3181c00b4c0a36ddb5fd909db8fe38d1bb620e97c5ed0e68a985».«result» «M» «a» «Q» «r» «hM» «ha» «hQ» «hr» ) ) ( «And».«left» ( «And».«right» ( «Mitty_6eaea6643dcf3181c00b4c0a36ddb5fd909db8fe38d1bb620e97c5ed0e68a985».«result» «M» «a» «Q» «r» «hM» «ha» «hQ» «hr» ) ) )
  exact «Mitty_1c11d3bca464425e3e7a5641bec6b4b279d9a7c7a21ac4ab59efe439c12d7c0b».«result» «M» «a» «Q» «r» «hM» «ha» «hQ» ( «And».«left» ( «Mitty_6eaea6643dcf3181c00b4c0a36ddb5fd909db8fe38d1bb620e97c5ed0e68a985».«result» «M» «a» «Q» «r» «hM» «ha» «hQ» «hr» ) ) ( «And».«left» ( «And».«right» ( «Mitty_6eaea6643dcf3181c00b4c0a36ddb5fd909db8fe38d1bb620e97c5ed0e68a985».«result» «M» «a» «Q» «r» «hM» «ha» «hQ» «hr» ) ) )
