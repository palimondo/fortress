(*******************************************************************************
    Copyright 2008,2009, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************)

api File
import FlatString.FlatString
import FileSupport.{...}
import Stream.{ WriteStream }

FileReadStream(filename: String): FileReadStream

(** A %FileReadStream% represents a readable stream backed by a file
    named %fileName%.  Its members are those of %ReadStream%, which
    documents them. **)
object FileReadStream(fileName: String, under: JavaBufferedReader) extends { ReadStream, FileStream }
end

(** A %FileWriteStream% represents a writable stream backed by a file
    named %fileName%. **)

FileWriteStream(fileName:String):  FileWriteStream

object FileWriteStream(fileName: String, under: JavaBufferedWriter) extends { FileStream, WriteStream }
    (** %write(FlatString)% and %write(Char)% are the primitive mechanisms for writing
        characters to the end of a %FileWriteStream%. **)
    write(x:FlatString):()
    write(c:Char):()
    (** %write(Any)% converts its argument to a String using %toString%
        and appends the result to the stream. **)
    write(s:String):()
    write(x:Any):()

    (** %writes% converts each of the generated elements to a string
        using %asString% unless the element is already a %String% in
        which case it is left alone.  The resulting strings are
        appended together to the end of the stream.  To avoid
        interleaving with concurrent output to the same stream, this
        append step is done monolithically. **)
    writes(x:Generator[\Any\]):()

    (** %print% is a varargs function that works much like %writes% **)
    print(x:Any...):()

    (** %println% is a varargs function that works much like %writes%,
        but in addition appends a final newline character "\\n" at the
        same time. **)
    println(x:Any...):()

    (** %flush% any output to the stream that is still buffered. **)
    flush():()

    (** %close% the stream. **)
    close():()
end

end
