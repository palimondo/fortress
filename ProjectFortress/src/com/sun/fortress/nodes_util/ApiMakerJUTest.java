package com.sun.fortress.nodes_util;

import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.PrintStream;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;

import com.sun.fortress.Shell;
import com.sun.fortress.useful.TestCaseWrapper;

/** The api that `fortress api` writes declares what no other api that the component exports declares, so the export check takes the component with it. */
public class ApiMakerJUTest extends TestCaseWrapper {

    private File dir;

    protected void setUp() throws Exception {
        dir = Files.createTempDirectory("ApiMakerJUTest").toFile();
    }

    private String write(String name, String source) throws Exception {
        File f = new File(dir, name);
        Files.write(f.toPath(), source.getBytes(StandardCharsets.UTF_8));
        return f.getPath();
    }

    /** What the command prints, after its exit code. */
    private static String command(String... tokens) throws Throwable {
        PrintStream out = System.out, err = System.err;
        ByteArrayOutputStream said = new ByteArrayOutputStream();
        PrintStream to = new PrintStream(said, true, "UTF-8");
        int rc;
        System.setOut(to);
        System.setErr(to);
        try {
            rc = Shell.subMain(tokens);
        } finally {
            System.setOut(out);
            System.setErr(err);
        }
        return rc + ":" + said.toString("UTF-8");
    }

    /** The tool writes this api of the component, and the checker takes the component with it. */
    private void assertWritten(String component, String expected) throws Throwable {
        File source = new File(dir, component + ".fss"), api = new File(dir, component + ".fsi");
        String said = command("api", "-out", api.getPath(), source.getPath());
        assertTrue("the tool: " + said, said.startsWith("0:"));
        String written = new String(Files.readAllBytes(api.toPath()), StandardCharsets.UTF_8);
        assertEquals("the written api", expected, written.replaceAll("\\s+", " ").trim());
        assertEquals("the check", "0:", command("typecheck", source.getPath()));
    }

    public void testRunOfExecutable() throws Throwable {
        write("AmProgram.fss", "component AmProgram\nexport { AmProgram, Executable }\n" +
            "twice(x: ZZ32): ZZ32 = 2 x\nrun(): () = println(twice(2))\nend\n");
        assertWritten("AmProgram", "api AmProgram twice(x: ZZ32): ZZ32 end");
    }

    /** Declarations of each kind in an api and in one that an exported api comprises: the component's own api declares the rest, and imports the types that it uses. */
    public void testDeclarationsOfOtherApis() throws Throwable {
        write("AmPart.fsi", "api AmPart\ntrait Held end\nobject Pin end\nhalf(x: ZZ32): ZZ32\nend\n");
        write("AmWhole.fsi", "api AmWhole comprises { AmPart }\nend\n");
        write("AmOther.fsi", "api AmOther\nlevel: ZZ32\nover: (ZZ32, ZZ32) -> ZZ32\nunder: (ZZ32, String) -> ZZ32\nback: String -> String\nlist(xs: ZZ32...): ZZ32\nplain(x: ZZ32): ZZ32\n" +
            "same[\\T\\](x: T): T\ntype Pair = (ZZ32, ZZ32)\nend\n");
        write("AmMany.fss", "component AmMany\nexport { AmMany, AmWhole, AmOther }\n" +
            "trait Held end\nobject Pin end\nhalf(x: ZZ32): ZZ32 = x\nhalf(x: String): String = x\n" +
            "level: ZZ32 = 1\nheight: ZZ32 = 2\nover(x: ZZ32, y: ZZ32): ZZ32 = x\nunder(x, y: String) = x\nback(x) = x\nlist(xs: ZZ32...): ZZ32 = 1\nlist(x: String): ZZ32 = 2\n" +
            "plain(x) = x\nsame[\\T\\](x: T): T = x\ntype Pair = (ZZ32, ZZ32)\ntype Three = (ZZ32, ZZ32, ZZ32)\n" +
            "object Kept extends Held end\nuse(x: Pin, y: Pair): Held = Kept\nend\n");
        assertWritten("AmMany", "api AmMany import AmPart.{ Held, Pin } import AmOther.Pair " +
            "half(x: String): String height: ZZ32 list(x: String): ZZ32 type Three = (ZZ32, ZZ32, ZZ32) " +
            "object Kept extends Held end use(x: Pin, y: Pair): Held end");
    }

    /** A contract that stays names a variable, a function and an operator of another api: the written api imports them too, an operator alone in braces and a long list without a break before the dot. */
    public void testNamesOfContracts() throws Throwable {
        write("AmLimit.fsi", "api AmLimit\ntrait Held end\nlevel: ZZ32\nunused: ZZ32\nopr OTIMES(a: Held, b: Held): Boolean\nend\n");
        write("AmRule.fsi", "api AmRule\nopr OPLUS(a: ZZ32, b: ZZ32): Boolean\nend\n");
        write("AmLong.fsi", "api AmLong\nlowestOfTheLevels: ZZ32\nhighestOfTheLevels: ZZ32\nmiddleOfTheLevels: ZZ32\nend\n");
        write("AmContract.fss", "component AmContract\nexport { AmContract, AmLimit, AmRule, AmLong }\n" +
            "trait Held end\nlevel: ZZ32 = 1\nunused: ZZ32 = 2\nopr OTIMES(a: Held, b: Held): Boolean = true\n" +
            "opr OPLUS(a: ZZ32, b: ZZ32): Boolean = true\n" +
            "lowestOfTheLevels: ZZ32 = 1\nhighestOfTheLevels: ZZ32 = 9\nmiddleOfTheLevels: ZZ32 = 5\n" +
            "over(x: ZZ32): ZZ32 requires { x > level } = x\nmeet(x: Held): ZZ32 requires { x OTIMES x } = 1\n" +
            "both(x: ZZ32): ZZ32 requires { x OPLUS x } = x\n" +
            "range(x: ZZ32): ZZ32 requires { x > lowestOfTheLevels, x < highestOfTheLevels, x > middleOfTheLevels } = x\nend\n");
        assertWritten("AmContract", "api AmContract import AmLimit.{ Held, level, opr OTIMES } import AmRule.{ opr OPLUS } " +
            "import AmLong. { lowestOfTheLevels, highestOfTheLevels, middleOfTheLevels } " +
            "over(x: ZZ32): ZZ32 requires { x > level } meet(x: Held): ZZ32 requires { x OTIMES x } " +
            "both(x: ZZ32): ZZ32 requires { x OPLUS x } " +
            "range(x: ZZ32): ZZ32 requires { x > lowestOfTheLevels, x < highestOfTheLevels, x > middleOfTheLevels } end");
    }

    /** One type under two names, a type alias's or an import's: a function that another api declares at either is left out. */
    public void testTypesUnderTwoNames() throws Throwable {
        write("AmHeld.fsi", "api AmHeld\ntrait Held end\nend\n");
        write("AmLib.fsi", "api AmLib\ntrait Far end\nend\n");
        write("AmShape.fsi", "api AmShape\nimport AmHeld.{Held => H}\nimport AmLib.{Far}\ntype Pair = (ZZ32, ZZ32)\ntype Two[\\T\\] = (T, T)\n" +
            "byName(p: Pair): ZZ32\nbyType(p: (ZZ32, ZZ32)): ZZ32\nbyTwo(p: Two[\\Pair\\]): ZZ32\nbyImport(x: H): ZZ32\nbyFar(x: Far): ZZ32\nbyBound[\\T extends H\\](x: T): ZZ32\nend\n");
        write("AmTypes.fss", "component AmTypes\nimport AmLib.{Far => F}\nexport { AmTypes, AmHeld, AmShape }\n" +
            "trait Held end\ntype Pair = (ZZ32, ZZ32)\ntype Two[\\T\\] = (T, T)\n" +
            "byName(p: (ZZ32, ZZ32)): ZZ32 = 1\nbyType(p: Pair): ZZ32 = 1\nbyTwo(p: ((ZZ32, ZZ32), (ZZ32, ZZ32))): ZZ32 = 1\n" +
            "byImport(x: Held): ZZ32 = 1\nbyFar(x: F): ZZ32 = 1\nbyBound[\\T extends Held\\](x: T): ZZ32 = 1\nkept(p: Pair): ZZ32 = 1\nend\n");
        assertWritten("AmTypes", "api AmTypes import AmLib.Far => F import AmShape.Pair kept(p: Pair): ZZ32 end");
        String source = write("AmBound.fss", "component AmBound\nexport { AmBound }\ntype Fn = ZZ32 -> ZZ32\nf[\\T extends Fn\\](x: T): ZZ32 = 1\nend\n");
        String said = command("api", source);
        assertTrue("the tool, at a bound that is no trait type: " + said, said.startsWith("0:"));
    }

    public void testAnExportedApiThatIsMissing() throws Throwable {
        String source = write("AmAlone.fss", "component AmAlone\nexport { AmAlone, AmNowhere }\nf(): ZZ32 = 1\nend\n");
        String said = command("api", source);
        assertFalse("the tool cannot tell what the missing api declares: " + said, said.startsWith("0:"));
        assertTrue("the message names the api: " + said, said.contains("AmNowhere"));
    }
}
