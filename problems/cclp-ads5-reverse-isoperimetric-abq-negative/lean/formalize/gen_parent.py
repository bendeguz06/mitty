from fz import *
HF = f"({L('horizon-forward')} rp a b q g m hrp hm hroot)"
S = ["intro rp a b q g m hrp hg ha hb habq hm hroot",
     f"apply {L('rpow-reduction')}",
     f"exact {L('area-pos')} rp a b q g hrp ha hb {HF}",
     f"exact {L('volume-pos')} rp a b q g hrp hg ha hb",
     f"exact {L('clear-denominators')} rp a b q g hrp ha hb ({L('core-poly')} rp a b q g hrp hg ha hb habq {HF})"]
save("parent", S)
