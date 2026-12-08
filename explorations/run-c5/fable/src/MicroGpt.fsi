(* MicroGpt -- microGPT in Fortress (explorations/run-c5/fable): the sizes are
   the static parameters of Gpt, written once by the call that makes it. *)
api MicroGpt
import MicroGptData.{...}

object Gpt⟦nat d, nat n, nat H, nat c, nat V⟧()
    docs: Corpus⟦n,V⟧
    (* the weights as loaded: one vector, the nine matrices in order *)
    θ0(): Vector⟦RR64,2 V d + n d + 12 d d⟧
    (* the loss of the documents b at the weights θ, and its gradient in θ's layout *)
    step⟦nat B, nat s⟧(θ: Vector⟦RR64,s⟧, b: Vector⟦ZZ32,B⟧): (RR64, Vector⟦RR64,s⟧)
    train(): ()
end
(* Adam's step t, from 1, with the gradient g: m, v and θ are updated where they are *)
adam⟦nat s⟧(θ: Vector⟦RR64,s⟧, m: Vector⟦RR64,s⟧, v: Vector⟦RR64,s⟧, g: Vector⟦RR64,s⟧, t: ZZ32): ()
η(t: ZZ32): RR64
end
