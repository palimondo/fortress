api XXXApiContractApplied
isPositive(x: ZZ32): Boolean
half(x: ZZ32): ZZ32 requires { isPositive(x) }
end
