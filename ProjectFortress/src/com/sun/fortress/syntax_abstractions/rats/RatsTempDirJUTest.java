package com.sun.fortress.syntax_abstractions.rats;

import java.io.File;
import java.io.FileWriter;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.util.Comparator;
import java.util.stream.Stream;

import junit.framework.TestCase;

/* The folder that RatsUtil.getTempDir makes for a grammar's generated parser is deleted, with the files and folders in it, when its JVM exits. */
public class RatsTempDirJUTest extends TestCase {

    public static class MakeParserFolder {
        public static void main(String[] args) throws Exception {
            String dir = RatsUtil.getTempDir();
            File nested = new File(dir + RatsUtil.TEMPLATEPARSER);
            if (!nested.mkdirs()) throw new IllegalStateException("could not make " + nested);
            try (FileWriter w = new FileWriter(new File(nested, "TemplateParser.java"))) {
                w.write("class TemplateParser {}\n");
            }
            System.out.println(dir);
        }
    }

    public void testParserFolderDeletedAtExit() throws Exception {
        File tmp = Files.createTempDirectory("ratstempdir").toFile();
        try {
            String java = System.getProperty("java.home") + File.separator + "bin" + File.separator + "java";
            ProcessBuilder pb = new ProcessBuilder(java, "-cp", System.getProperty("java.class.path"),
                                                   "-Djava.io.tmpdir=" + tmp.getCanonicalPath(),
                                                   MakeParserFolder.class.getName());
            pb.redirectError(ProcessBuilder.Redirect.INHERIT);
            Process p = pb.start();
            String out = new String(p.getInputStream().readAllBytes(), StandardCharsets.UTF_8).trim();
            assertEquals("exit code of MakeParserFolder, which printed:\n" + out, 0, p.waitFor());
            assertTrue("the parser folder " + out + " is made under " + tmp,
                       out.startsWith(tmp.getCanonicalPath() + File.separator) && out.contains("rats"));
            String[] left = tmp.list((d, name) -> name.startsWith("fortress") && name.endsWith("rats"));
            assertEquals("parser folders left in " + tmp + ": " + String.join(", ", left), 0, left.length);
        } finally {
            try (Stream<java.nio.file.Path> s = Files.walk(tmp.toPath())) {
                s.sorted(Comparator.reverseOrder()).forEach(q -> q.toFile().delete());
            }
        }
    }
}
