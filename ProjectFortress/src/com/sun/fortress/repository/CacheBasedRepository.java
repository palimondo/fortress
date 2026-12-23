 /*******************************************************************************
    Copyright 2008,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.repository;

import com.sun.fortress.compiler.NamingCzar;
import com.sun.fortress.compiler.TaggedApiName;
import com.sun.fortress.compiler.environments.SimpleClassLoader;
import com.sun.fortress.compiler.index.ApiIndex;
import com.sun.fortress.compiler.index.ComponentIndex;
import com.sun.fortress.exceptions.shell.RepositoryError;
import com.sun.fortress.nodes.APIName;
import com.sun.fortress.nodes.CompilationUnit;
import com.sun.fortress.nodes.Component;
import com.sun.fortress.nodes_util.NodeComparator;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.scala_src.typechecker.IndexBuilder;
import com.sun.fortress.useful.BATree;
import com.sun.fortress.useful.Debug;
import com.sun.fortress.useful.Fn;
import com.sun.fortress.useful.WholeFile;

import java.io.File;
import java.io.IOException;
import java.nio.file.Files;
import java.util.List;
import java.util.Map;

/**
 * The trees of analyzed apis and components, in one folder of the store.  A tree's file is named by the hash of all that the
 * tree was made from (Fingerprint), and never changes: another source, or another library, gives another file.
 */
public class CacheBasedRepository { // extends StubRepository implements FortressRepository {


    protected final BATree<APIName, ApiIndex> apis = new BATree<APIName, ApiIndex>(NodeComparator.apiNameComparer);

    protected final BATree<APIName, ComponentIndex> components =
            new BATree<APIName, ComponentIndex>(NodeComparator.apiNameComparer);

    protected final String pwd;

    private final DerivedFiles<CompilationUnit> apiTrees;
    private final DerivedFiles<CompilationUnit> componentTrees;

    /* What a component publishes, and what its code has asked of other components, each beside the component's tree. */
    private final DerivedFiles<ComponentFacts> facts;
    private final DerivedFiles<List<String>> questions;

    public CacheBasedRepository(String _pwd) {
        pwd = _pwd;
        apiTrees = new DerivedFiles<CompilationUnit>(new IOAst(new Fn<TaggedApiName, String>() {
            @Override
            public String apply(TaggedApiName name) {
                return apiFile(name);
            }
        }));
        componentTrees = new DerivedFiles<CompilationUnit>(new IOAst(new Fn<TaggedApiName, String>() {
            @Override
            public String apply(TaggedApiName name) {
                return componentFile(name);
            }
        }));
        facts = new DerivedFiles<ComponentFacts>(new IOBeside<ComponentFacts>(".facts") {
            public ComponentFacts read(TaggedApiName name) throws IOException {
                return ComponentFacts.read(file(name));
            }
            public void write(TaggedApiName name, ComponentFacts x) throws IOException {
                x.write(file(name));
            }
        });
        questions = new DerivedFiles<List<String>>(new IOBeside<List<String>>(".questions") {
            public List<String> read(TaggedApiName name) throws IOException {
                return Files.readAllLines(file(name).toPath());
            }
            public void write(TaggedApiName name, List<String> x) throws IOException {
                WholeFile.write(file(name), x.isEmpty() ? "" : String.join("\n", x) + "\n");
            }
        });
    }

    /* Texts beside the components' trees. */
    private abstract class IOBeside<T> implements IO<TaggedApiName, T> {
        private final String suffix;

        IOBeside(String suffix) {
            this.suffix = suffix;
        }

        File file(TaggedApiName name) {
            return new File(componentFile(name) + suffix);
        }

        public boolean has(TaggedApiName name) {
            return file(name).exists();
        }
    }

    private String apiFile(TaggedApiName name) {
        return ProjectProperties.apiFileName(pwd, NamingCzar.deCaseName(name));
    }

    String componentFile(TaggedApiName name) {
        return ProjectProperties.compFileName(pwd, NamingCzar.deCaseName(name));
    }

    public Map<APIName, ApiIndex> apis() {
        return apis;
    }

    public Map<APIName, ComponentIndex> components() {
        return components;
    }

    /** The api of this name in the store, or null. */
    ApiIndex getApi(TaggedApiName name) {
        CompilationUnit tree = apiTrees.get(name);
        ApiIndex ci = apis.get(name.getName());
        if (tree != null && (ci == null || ci.ast() != tree)) {
            ci = (ApiIndex) IndexBuilder.buildCompilationUnitIndex(tree, new File(apiFile(name)).lastModified(), true);
            apis.put(name.getName(), ci);
        }
        return tree == null ? null : ci;
    }

    /** The component of this name in the store, or null. */
    ComponentIndex getComponent(TaggedApiName name) {
        CompilationUnit tree = componentTrees.get(name);
        ComponentIndex ci = components.get(name.getName());
        if (tree != null && (ci == null || ci.ast() != tree)) {
            ci = (ComponentIndex) IndexBuilder.buildCompilationUnitIndex(tree, new File(componentFile(name)).lastModified(), false);
            components.put(name.getName(), ci);
        }
        return tree == null ? null : ci;
    }

    /** The tree of the component of this name in the store, or null. */
    Component getTree(TaggedApiName name) {
        return (Component) componentTrees.get(name);
    }

    public void addApi(APIName name, ApiIndex def) {
        checkName(name, def.ast());
        Debug.debug(Debug.Type.REPOSITORY, 2, "Api ", name, " created at ", def.modifiedDate());
        apis.put(name, def);
    }

    private void checkName(APIName name, CompilationUnit ast) throws RepositoryError {
        APIName actual = ast.getName();
        if (!actual.equals(name)) {
            //boolean flag = actual.equals(name);
            throw new RepositoryError(actual + " cannot be cached under name " + name);
        }
    }

    public void addComponent(APIName name, ComponentIndex def) {
        checkName(name, def.ast());
        Debug.debug(Debug.Type.REPOSITORY, 2, "addComponent: Component ", name, " created at ", def.modifiedDate());
        // Cache component for quick retrieval.
        components.put(name, def);
    }

    /** Puts a tree into the store. */
    void keep(CompilationUnit tree, Fingerprint madeFrom) throws IOException {
        TaggedApiName name = madeFrom.name(tree.getName());
        boolean component = tree instanceof Component;
        DerivedFiles<CompilationUnit> trees = component ? componentTrees : apiTrees;
        if (trees.get(name) == tree) return;   // its code alone was made now
        madeFrom.writeBeside(new File(component ? componentFile(name) : apiFile(name)));
        trees.put(name, tree);
        StoreSweep.sweep(pwd, tree.getName());
    }

    /** What the component of this name in the store publishes, or null. */
    ComponentFacts getFacts(TaggedApiName name) {
        return facts.get(name);
    }

    void keepFacts(TaggedApiName name, ComponentFacts x) {
        facts.put(name, x);
    }

    /** What the code of the component of this name asked of other components when it was made last, or null. */
    List<String> getQuestions(TaggedApiName name) {
        return questions.get(name);
    }

    void keepQuestions(TaggedApiName name, List<String> x) {
        questions.put(name, x);
    }

    public void deleteApi(APIName name) {
        apis.remove(name);
    }

    public void deleteComponent(APIName name) {
        components.remove(name);
        SimpleClassLoader.reloadEnvironment(NodeUtil.nameString(name));
    }

    /** Leaves the component's tree to the disk alone, or takes it out of the store. */
    void forget(TaggedApiName name, boolean andTheFileToo) {
        componentTrees.forget(name);
        facts.forget(name);
        questions.forget(name);
        if (andTheFileToo) new File(componentFile(name)).delete();
    }

    public void clear() {
        for (APIName apiName : apis.keySet()) {
            deleteApi(apiName);
        }
        for (APIName componentName : components.keySet()) {
            deleteComponent(componentName);
        }
        apiTrees.clear();
        componentTrees.clear();
        facts.clear();
        questions.clear();
    }


}
