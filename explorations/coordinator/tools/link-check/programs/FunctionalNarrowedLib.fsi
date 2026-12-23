api FunctionalNarrowedLib

trait Colour
    abstract getter name(): String
    mix(self, other: Colour): Colour
end

twice(c: Colour): Colour

end
