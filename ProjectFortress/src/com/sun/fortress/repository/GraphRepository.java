 /*******************************************************************************
    Copyright 2008,2012, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.repository;

import com.sun.fortress.Shell;
import com.sun.fortress.compiler.*;
import com.sun.fortress.compiler.Parser.Result;
import com.sun.fortress.compiler.phases.PhaseOrder;
import static com.sun.fortress.compiler.WellKnownNames.defaultLibrary;
import com.sun.fortress.compiler.index.ApiIndex;
import com.sun.fortress.compiler.index.CompilationUnitIndex;
import com.sun.fortress.compiler.index.ComponentIndex;
import com.sun.fortress.exceptions.CompilerError;
import com.sun.fortress.exceptions.MultipleStaticError;
import com.sun.fortress.exceptions.ProgramError;
import com.sun.fortress.exceptions.StaticError;
import com.sun.fortress.exceptions.WrappedException;
import com.sun.fortress.exceptions.shell.ShellException;
import com.sun.fortress.nodes.*;
import com.sun.fortress.nodes_util.NodeComparator;
import com.sun.fortress.nodes_util.NodeFactory;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.nodes_util.Unprinter;
import com.sun.fortress.repository.graph.*;
import com.sun.fortress.runtimeSystem.ByteCodeWriter;
import com.sun.fortress.scala_src.typechecker.FollowUps;
import com.sun.fortress.scala_src.typechecker.Formula;
import com.sun.fortress.scala_src.typechecker.IndexBuilder;
import com.sun.fortress.scala_src.typechecker.staticenv.KindEnv;
import com.sun.fortress.useful.BATree;
import com.sun.fortress.useful.Debug;
import com.sun.fortress.useful.Fn;
import com.sun.fortress.useful.Path;
import com.sun.fortress.useful.Useful;
import edu.rice.cs.plt.iter.IterUtil;
import edu.rice.cs.plt.tuple.Option;
import edu.rice.cs.plt.tuple.OptionUnwrapException;
import com.sun.fortress.useful.Pair;
import com.sun.fortress.linker.Linker;


import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileNotFoundException;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.util.*;
import java.util.jar.JarFile;
import java.util.jar.JarOutputStream;

/* A graph-based repository. This repository determines the dependency structure
 * before any components/APIs are compiled so that they can be compiled in an
 * efficient and deterministic order.
 *
 * When compiling a .fsi file, the .fsi depends on the transitive
 * closure of dependencies of the APIs it imports and comprises.
 *
 * When only compiling a .fss file, the .fss depends on its imported
 * and exported APIs, and the transitive closure of the APIs they
 * depend on.
 *
 * When linking a .fss file, the .fss depends on its imported and
 * exported APIs. Components that implement those APIs are added to
 * the graph.
 */
public class GraphRepository extends StubRepository implements FortressRepository {

    /* stores the nodes and their relationships */
    private Graph<GraphNode> graph;
    /* current source path */
    private Path path;
    /* underlying cache of compiled files */
    private CacheBasedRepository cache;
    /* true if a recompile is needed */
    private boolean needUpdate = true;
    /* If link is true then pull in a component for an API */
    private boolean link = false;
    /* The program that is linked, and its code, where the store has it. Its name means that code only when all parts are
     * made: a link that is refused leaves the program as it was. */
    private APIName program = null;
    private TaggedApiName programsCode = null;
    
    /* The nodes that the store does not have, which refreshGraph makes. */
    private final Set<GraphNode> unmade = new HashSet<GraphNode>();

    /* The nodes that loadAll has seen. */
    private final Set<GraphNode> loaded = new HashSet<GraphNode>();

    /* What a node is made from, once it was asked. */
    private final Map<GraphNode, Fingerprint> fingerprints = new HashMap<GraphNode, Fingerprint>();

    /* The hash of each source, by its file's name, as this repository first met it. */
    private final Map<String, String> sources = new HashMap<String, String>();

    /* The phases that this repository runs, where they are not the command's: a check for facts makes no code. */
    private PhaseOrder[] phases = null;

    /* Whether the command writes out the tree that it makes. */
    private boolean writesTree = false;

    /* What each component that is made here publishes, and what its code asks of other components. */
    private final Map<String, ComponentFacts> published = new HashMap<String, ComponentFacts>();
    private final Map<String, SortedSet<String>> asked = new HashMap<String, SortedSet<String>>();

    /* What other components publish, as their sources stand. */
    private final Map<String, ComponentFacts> others = new HashMap<String, ComponentFacts>();

    ForeignJava foreignJava = ForeignJava.only;

    public GraphRepository(Path p, CacheBasedRepository cache) throws IOException {
        this.path = p;
        this.cache = cache;
        graph = new Graph<GraphNode>();
        addRoots();
    }

    private GraphRepository(Path p, String cacheDir) throws IOException {
        this(p, new CacheBasedRepository(cacheDir));
    }

    /** The command writes its component's tree out: it makes that tree itself, where it stops before the last phase, and takes no finished one. */
    public void writesTree() {
        writesTree = true;
    }

    public boolean isForeign(APIName name) {
        return foreignJava.definesApi(name);
    }

    private static String[] roots() {
        /* files that are dependencies of everything */
        return defaultLibrary();
    }

    /* by default all the root APIs should be added to the graph
     * and set as dependencies for everything else.
     */
    private void addRoots() throws IOException {
        for (String root : roots()) {
            APIName name = NodeFactory.makeAPIName(NodeFactory.shellSpan, root);
            File api_file = getApiFile(name);
            ApiGraphNode api = new ApiGraphNode(name, api_file);
            graph.addNode(api);
        }

        for (String root : roots()) {
            ApiGraphNode node =
                    (ApiGraphNode) graph.find(ApiGraphNode.key(NodeFactory.makeAPIName(NodeFactory.shellSpan, root)));
            try {
                for (APIName api : dependencies(node)) {
                    Debug.debug(Debug.Type.REPOSITORY, 2, "Add edge ", api);
                    graph.addEdge(node, addApiGraph(api));
                }
            }
            catch (FileNotFoundException e) {
            }
            catch (IOException e) {
            }
        }
    }

    @Override
    public Map<APIName, ApiIndex> apis() {
        return foreignJava.augmentApiMap(cache.apis.copy());
    }

    @Override
    public Map<APIName, ComponentIndex> components() {
        return cache.components();
    }

    /* getApi and getComponent add an API/component to the graph, find all the
     * dependencies (via addApiGraph/addComponentGraph) and recompile everything.
     */
    @Override
    public ApiIndex getApi(APIName name) throws FileNotFoundException, IOException, StaticError {
        Debug.debug(Debug.Type.REPOSITORY, 2, "Get API for ", name);

        ApiGraphNode node = addApiGraph(name);
        refreshGraph();
        try {
            return node.getApi().unwrap();
        }
        catch (OptionUnwrapException o) {
            throw StaticError.make("Cannot find API " + name +
                                   " in the repository. This should not happen, please contact a developer.");
        }
    }

    @Override
    public ComponentIndex getComponent(APIName name) throws FileNotFoundException, IOException, StaticError {
        Debug.debug(Debug.Type.REPOSITORY, 2, "Get component for ", name);

        // Generate jar files for new aliases
        
        ComponentGraphNode node = addComponentGraph(name);
        refreshGraph();
        if (programsCode != null) bind(name, programsCode);
        if (makesCode() && !link) ComponentCode.unlink(name);
        
        Linker.linkAll();
        
        try {
            return node.getComponent().unwrap();
        }
        catch (OptionUnwrapException o) {
            throw StaticError.make("Cannot find component " + name + " in the repository. " +
                                   "This should not happen, please contact a developer.");
        }
    }

    /* Add an API node to the graph and return the node. It remains empty until
     * refreshGraph, which knows by the whole graph whether the store has it.
     */
    private ApiGraphNode addApiGraph(APIName name) throws FileNotFoundException, IOException {
        Debug.debug(Debug.Type.REPOSITORY, 2, "Add API graph ", name);
        ApiGraphNode node = (ApiGraphNode) graph.find(ApiGraphNode.key(name));
        if (node == null) {

            if (foreignJava.definesApi(name)) {
                // A native API has no entry: it is made in each run that meets it.
                needUpdate = true;
                node = new ApiGraphNode(name, "ForeignJava");
                graph.addNode(node);
                return node;
            }

            /* a new node was added, a recompile is needed */
            needUpdate = true;
            File api_file = getApiFile(name);
            node = new ApiGraphNode(name, api_file);
            graph.addNode(node);
            /* make this API depend on the APIs it imports and comprises */
            for (APIName api : dependencies(node)) {
                Debug.debug(Debug.Type.REPOSITORY, 2, "Add edge ", api);
                graph.addEdge(node, addApiGraph(api));
            }
            /* and depend on all the root APIs */
            for (String root : roots()) {
                graph.addEdge(node, addApiGraph(NodeFactory.makeAPIName(NodeFactory.shellSpan, root)));
            }
        }
        return node;
    }

    /* same thing, but add a component */
    private ComponentGraphNode addComponentGraph(APIName name) throws FileNotFoundException, IOException, StaticError {
        Debug.debug(Debug.Type.REPOSITORY, 2, "Add component graph ", name);
        ComponentGraphNode node = (ComponentGraphNode) graph.find(ComponentGraphNode.key(name));
        if (node == null) {
            /* a new node was added, a recompile is needed */
            needUpdate = true;
            File component_file = getComponentFile(name);
            node = new ComponentGraphNode(name, component_file);
            graph.addNode(node);

            /* Make this component depend on the APIs it imports.
             * For now, calling nodeDependsOnApi when linking will
             * also make this component depend on a component with the same name as
             * the API it imports.
             */
            for (APIName api : collectComponentImports(nodeToComponent(node))) {
                Debug.debug(Debug.Type.REPOSITORY,
                            2,
                            "Recording that component " + node + " depends on API/component ",
                            api);
                nodeDependsOnApi(node, api);
            }

            /* Make this component depend on the APIs it exports.
             * Do not attempt to add components with the same names as
             * these exports.
             */
            for (APIName api : collectComponentExports(nodeToComponent(node))) {
                Debug.debug(Debug.Type.REPOSITORY, 2, "Recording that component " + node + " depends on API ", api);
                // nodeDependsOnApiNotComponent(node, api);
                graph.addEdge(node, addApiGraph(api));
            }

            /* Make this component depend on all the root APIs */
            for (String root : roots()) {
                nodeDependsOnApi(node, NodeFactory.makeAPIName(NodeFactory.shellSpan, root));
            }
        }
        
        return node;
    }

    private void nodeDependsOnApiNotComponent(ComponentGraphNode node, APIName api) throws FileNotFoundException,
                                                                                           IOException {
        Debug.debug(Debug.Type.REPOSITORY, 2, "Add edge from component " + node.getName() + " to API ", api);
        graph.addEdge(node, addApiGraph(api));
    }

    private void nodeDependsOnApi(ComponentGraphNode node, APIName api) throws FileNotFoundException, IOException {
        Debug.debug(Debug.Type.REPOSITORY, 2, "Add edge from component " + node.getName() + " to API ", api);
        graph.addEdge(node, addApiGraph(api));
        boolean b = foreignJava.definesApi(api);
        // System.err.println("b="+b);
        if (link && !b) {
            Debug.debug(Debug.Type.REPOSITORY, 1, "Linking component ", node.getName(), " to component ", api);
            // Add element, but no API
            
            // At this point, the question is: which component do we want to add? 
            // We need to query the repository to know which component is exporting this API
            // this has to depend on node as well as on api
            
            APIName implementer = Linker.whoIsImplementingMyAPI(node.getName(), api);
            addComponentGraph(implementer);
            
        }
    }

    private void addComponentComprisesDependencies(ComponentGraphNode node) throws FileNotFoundException, IOException {
        for (APIName name : node.getComponent().unwrap().comprises()) {
            addComponentGraph(name);
        }
    }

    private File getComponentFile(APIName name) throws FileNotFoundException {
        return findFile(name, ProjectProperties.COMP_SOURCE_SUFFIX);
    }

    private File getApiFile(APIName name) throws FileNotFoundException {
        return findFile(name, ProjectProperties.API_SOURCE_SUFFIX);
    }

    public File findFile(APIName name, String suffix) throws FileNotFoundException {
    	
    	APIName n = Linker.whatToSearchFor(name);
    	
        String dotted = n.toString();
        String slashed = dotted.replace(".", "/");
        slashed = slashed + "." + suffix;
        File fdot;

        Debug.debug(Debug.Type.REPOSITORY, 3, "Finding file ", name);
        try {
            fdot = path.findFile(slashed);
        }
        catch (FileNotFoundException ex2) {
            throw new FileNotFoundException(
                    NodeUtil.getSpan(name) + ":\n    Could not find an implementation for API " + dotted +
                    " on path\n    " + path);
        }
        return fdot;
    }

    private List<APIName> dependencies(ApiGraphNode node) throws FileNotFoundException, StaticError {
        CompilationUnit cu = node.getApi().isSome() ? node.getApi().unwrap().ast() : readCUFor(node,
                                                                                               ProjectProperties.API_SOURCE_SUFFIX);

        Api a = (Api) cu;

        List<APIName> result = collectApiImports(a);
        result.addAll(collectApiComprises(a));
        return result;
    }

    private Component nodeToComponent(ComponentGraphNode node) throws FileNotFoundException, StaticError {
        CompilationUnit cu = node.getComponent().isSome() ? node.getComponent().unwrap().ast() : readCUFor(node,
                                                                                                           ProjectProperties.COMP_SOURCE_SUFFIX);

        return (Component) cu;

    }

    // private List<APIName> dependencies(ComponentGraphNode node) throws FileNotFoundException, StaticError {
    //     return collectComponentDependencies(nodeToComponent(node));
    // }

    /* reparse anything that is out of date; a unit that is refused keeps no other from its own check */
    private AnalyzeResult refreshGraph() throws FileNotFoundException, IOException, StaticError {
        AnalyzeResult result = new AnalyzeResult(IterUtil.<StaticError>empty());
        if (needUpdate) {
            needUpdate = false;
            loadAll();
            List<GraphNode> stale = graph.filter(new Fn<GraphNode, Boolean>() {
                @Override
                public Boolean apply(GraphNode node) {
                    // TODO is this strictly necessary for a native API?
                    return unmade.contains(node) || node instanceof ApiGraphNode && foreignJava.definesApi(node.getName());
                }
            });
            List<ApiGraphNode> reparseApis = new ArrayList<ApiGraphNode>();
            List<ComponentGraphNode> reparseComponents = new ArrayList<ComponentGraphNode>();
            for (GraphNode node : stale) {
                if (node instanceof ApiGraphNode) reparseApis.add((ApiGraphNode) node);
                else reparseComponents.add((ComponentGraphNode) node);
            }
            reparseComponents = sortComponents(reparseComponents);
            Debug.debug(Debug.Type.REPOSITORY, 1, "Out of date APIs ", reparseApis);
            Debug.debug(Debug.Type.REPOSITORY, 1, "Out of date components ", reparseComponents);
            /* these can be parsed all at once */
            result = parseApis(reparseApis);
            List<StaticError> ofApis = new ArrayList<StaticError>();
            for (StaticError error : result.errors()) ofApis.add(error);
            for (Map.Entry<APIName, ApiIndex> entry : result.apis().entrySet()) {
                GraphNode node = graph.find(ApiGraphNode.key(entry.getKey()));
                if (reparseApis.contains(node)) {
                    if (ofApis.isEmpty()) addApi(entry.getKey(), entry.getValue());
                    else ((ApiGraphNode) node).setApi(entry.getValue());
                }
            }
            List<RuntimeException> refusals = new ArrayList<RuntimeException>();
            if (!ofApis.isEmpty()) refusals.add(new MultipleStaticError(ofApis));

            /* but these have to be done in a specific order due to
             * syntax expansion requiring some components, like
             * FortressBuiltin, being parsed.
             * If syntax expansion was unable to execute code then all
             * the APIs and components could be parsed at the same time.
             */
            for (ComponentGraphNode node : reparseComponents) {
                try {
                    if (!ofApis.isEmpty()) {
                        checkAgainst(ofApis, node);
                        continue;
                    }
                    /* parseComponent will call Fortress.analyze which
                     * will call repository.add(component). That add() will
                     * call setComponent() on this node with the same component
                     * that parseComponent is going to return.
                     */
                    Component checked = makesCode() ? cache.getTree(nameInStore(node)) : null;
                    result = checked != null && !namesOpenedType(checked) ? parseComponent(checked, PhaseOrder.codePhaseOrder)
                                                                          : parseComponent(syntaxExpand(node, null), order());

                    // A program with a refused part stays as it was: the parts after that one are made for their refusals only.
                    if (!refusals.isEmpty()) {
                        ComponentCode.inTheMaking(node.getName()).delete();
                        continue;
                    }

                    for (Map.Entry<APIName, ComponentIndex> entry : result.components().entrySet()) {
                        if (reparseComponents.contains(graph.find(ComponentGraphNode.key(entry.getKey())))) {
                            addComponent(entry.getKey(), entry.getValue());
                        }
                    }

                    // At this point, the jar file should have been generated
                    Linker.generateAliases(node.getName());
                }
                catch (RuntimeException | Error | IOException e) {
                    if (errorsOf(e) != null) refusals.add((RuntimeException) e);
                    // What else ends the work on a component is told where nothing is refused, which can be its cause.
                    else if (refusals.isEmpty() || !Useful.canGoOnAfter(e)) throw e;
                }
            }
            if (refusals.size() == 1) throw refusals.get(0);
            if (!refusals.isEmpty()) {
                List<StaticError> all = new ArrayList<StaticError>();
                boolean ofCode = true;
                for (RuntimeException refusal : refusals) {
                    for (StaticError error : errorsOf(refusal)) all.add(error);
                    ofCode &= refusal instanceof CompilerError;
                }
                throw ofCode ? new CompilerError(all) : new MultipleStaticError(all);
            }
        }
        return result;
    }

    /* The errors of the program that e reports, or null where it reports none. */
    private static Iterable<? extends StaticError> errorsOf(Throwable e) {
        if (e instanceof MultipleStaticError) return (MultipleStaticError) e;
        if (e instanceof StaticError) return Collections.singletonList((StaticError) e);
        if (e instanceof CompilerError) return ((CompilerError) e).errors();
        return e instanceof ProgramError ? ((ProgramError) e).getStaticErrors() : null;
    }

    /* Check a component against apis with these errors, for its own errors only: nothing is made of it. */
    private void checkAgainst(List<StaticError> ofApis, ComponentGraphNode node) throws FileNotFoundException, IOException {
        GlobalEnvironment apis = new GlobalEnvironment.FromMap(parsedApis(new ArrayList<Api>()));
        Component component = syntaxExpand(node, apis);
        try {
            parseComponent(component, PhaseOrder.asFarAs(PhaseOrder.TYPECHECK, order()));
        }
        catch (StaticError e) {
            List<StaticError> errors = new ArrayList<StaticError>();
            for (StaticError error : errorsOf(e)) errors.add(error);
            errors = FollowUps.withoutThoseOf(ofApis, apis, component, errors);
            if (!errors.isEmpty()) throw new MultipleStaticError(errors);
        }
    }

    /*
     * The store.  A component or an api never changes once it is made.  Its name in the store holds the hash of all that it
     * was made from (Fingerprint), so to find it is to know that a new analysis would make the same one now, and no entry is
     * ever judged by its age.  A tree that a command took through a part of the phases only has a name that says so, and is
     * never found for a finished one.
     */

    /* Give each node that is new in the graph what the store has for it; what it has not, refreshGraph makes. */
    private void loadAll() throws IOException {
        List<GraphNode> components = new ArrayList<GraphNode>();
        for (GraphNode node : graph.nodes()) {
            if (foreignJava.definesApi(node) || !loaded.add(node)) continue;
            if (node instanceof ComponentGraphNode) components.add(node);
            else load(node);
        }
        for (GraphNode node : components) load(node);
    }

    private void load(GraphNode node) throws IOException {
        TaggedApiName name = nameInStore(node);
        if (node instanceof ApiGraphNode) {
            ApiIndex api = cache.getApi(name);
            if (api == null && !finishes()) api = cache.getApi(nameOfFinished(node));
            if (api != null) ((ApiGraphNode) node).setApi(api);
            else unmade.add(node);
        } else {
            List<String> questions = makesCode() ? cache.getQuestions(name) : null;
            TaggedApiName code = questions == null ? null : codeFingerprint(node, questions).name(node.getName());
            boolean made = makesCode() ? code != null && ComponentCode.has(code)
                         : order() != PhaseOrder.factsPhaseOrder || cache.getFacts(name) != null;
            ComponentIndex component = made ? cache.getComponent(name) : null;
            if (component == null && !finishes() && !writesTree) component = cache.getComponent(nameOfFinished(node));
            if (component != null) {
                ((ComponentGraphNode) node).setComponent(component);
                if (makesCode()) {
                    if (program != null && program.getText().equals(node.getName().getText())) programsCode = code;
                    else bind(node.getName(), code);
                }
            }
            else unmade.add(node);
        }
        Debug.debug(Debug.Type.REPOSITORY, 1, unmade.contains(node) ? "Not in the store: " : "In the store: ", name, " ", sourceName(node));
    }

    private static void bind(APIName component, TaggedApiName code) throws IOException {
        ComponentCode.bind(component, code);
        Linker.generateAliases(component);
    }

    /* What a node is made from, with no place on the disk: its own source and every api that it names, at any depth, by their
     * content; the Java classes that they import, and for a compile the helper classes that its own strings name; the library,
     * the compiler's settings and the compiler. */
    private Fingerprint fingerprint(GraphNode node) throws IOException {
        Fingerprint known = fingerprints.get(node);
        if (known != null) return known;
        SortedSet<String> read = new TreeSet<String>();
        SortedSet<String> java = new TreeSet<String>();
        for (GraphNode n : restsOn(node)) {
            read.add(sourceName(n) + " " + sourceHash(sourceName(n)));
            Map<org.objectweb.asm.Type, Long> classes = new HashMap<org.objectweb.asm.Type, Long>(foreignJava.classesImportedBy(n));
            if (n instanceof ComponentGraphNode && order() != PhaseOrder.interpreterPhaseOrder)
                classes.putAll(foreignJava.helpersNamedIn(sourceFile(sourceName(n))));
            for (Map.Entry<org.objectweb.asm.Type, Long> c : classes.entrySet())
                java.add(c.getKey().getInternalName() + " " + c.getValue());
        }
        Fingerprint f = new Fingerprint();
        f.add("unit", sourceName(node)).add("for", order() == PhaseOrder.interpreterPhaseOrder ? "walk" : "compile");
        f.add("compiler", ProjectProperties.IMPLEMENTATION_STAMP).add("settings", Shell.settings()).add("library", String.join(" ", roots()));
        for (String s : read) f.add("source", s);
        for (String s : java) f.add("java", s);
        fingerprints.put(node, f);
        return f;
    }

    /* A tree holds the place of its source, for the messages, so that its name does too: for a file of this checkout, the
     * place in it. */
    private Fingerprint finishedFingerprint(GraphNode node) throws IOException {
        return fingerprint(node).copy().add("place", Unprinter.withoutTree(node.getSourcePath()));
    }

    /* The same for the tree that this command makes, which may stop at an earlier phase. */
    private Fingerprint treeFingerprint(GraphNode node) throws IOException {
        Fingerprint f = finishedFingerprint(node);
        return finishes() ? f : f.add("until", order()[order().length - 1].name());
    }

    private TaggedApiName nameInStore(GraphNode node) throws IOException {
        return treeFingerprint(node).name(node.getName());
    }

    /* A finished tree serves also a command that stops before, unless it writes its tree out. */
    private TaggedApiName nameOfFinished(GraphNode node) throws IOException {
        return finishedFingerprint(node).name(node.getName());
    }

    /* A component's code was made also from the answers to these questions to other components. */
    private Fingerprint codeFingerprint(GraphNode node, Collection<String> questions) throws IOException {
        Fingerprint f = fingerprint(node).copy();
        for (String question : questions) {
            String[] q = question.split(" ", 2);
            f.add("fact", question + " " + ComponentFacts.digest(
                answer(node.getName(), NodeFactory.makeAPIName(NodeFactory.repoSpan, q[0]), q[1])));
        }
        return f;
    }

    /* Put the node, now made, into the store. */
    private void keep(GraphNode node, CompilationUnit tree) {
        unmade.remove(node);
        try {
            boolean code = node instanceof ComponentGraphNode && makesCode();
            if (sourcesChanged(node)) {
                if (!code) return;
                ComponentCode.inTheMaking(node.getName()).delete();
                throw StaticError.make("The sources of " + node.getName() + " changed while it was compiled. Compile it again.", tree);
            }
            ComponentFacts facts = published.get(node.getName().getText());
            if (facts != null) cache.keepFacts(nameInStore(node), facts);
            cache.keep(tree, treeFingerprint(node));
            if (code) {
                List<String> questions = new ArrayList<String>(asked.getOrDefault(node.getName().getText(), new TreeSet<String>()));
                cache.keepQuestions(nameInStore(node), questions);
                ComponentCode.keep(node.getName(), codeFingerprint(node, questions), facts);
            }
        }
        catch (IOException e) {
            throw new ShellException(e);
        }
    }

    /* Whether an edit came between the first look at one of the node's sources and now. */
    private boolean sourcesChanged(GraphNode node) throws IOException {
        for (GraphNode n : restsOn(node))
            if (!sourceHash(sourceName(n)).equals(Fingerprint.of(sourceFile(sourceName(n))))) return true;
        return false;
    }

    private PhaseOrder[] order() {
        return phases == null ? Shell.getPhaseOrder() : phases;
    }

    private boolean makesCode() {
        return Arrays.asList(order()).contains(PhaseOrder.CODEGEN);
    }

    /* Whether a unit's tree goes through all phases, the compiler's or walk's. */
    private boolean finishes() {
        return order() == PhaseOrder.compilerPhaseOrder || order() == PhaseOrder.interpreterPhaseOrder ||
               order() == PhaseOrder.factsPhaseOrder;
    }

    /* The node and the apis that its analysis reads: those that it names, at any depth, and the library's roots. */
    private Set<GraphNode> restsOn(GraphNode node) {
        Set<GraphNode> found = new LinkedHashSet<GraphNode>();
        Deque<GraphNode> next = new ArrayDeque<GraphNode>();
        next.add(node);
        for (String root : roots())
            next.add(graph.find(ApiGraphNode.key(NodeFactory.makeAPIName(NodeFactory.shellSpan, root))));
        while (!next.isEmpty()) {
            GraphNode n = next.remove();
            if (!foreignJava.definesApi(n) && found.add(n)) next.addAll(graph.depends(n));
        }
        return found;
    }

    private String sourceHash(String name) throws IOException {
        String hash = sources.get(name);
        if (hash == null) sources.put(name, hash = Fingerprint.of(sourceFile(name)));
        return hash;
    }

    private File sourceFile(String name) throws FileNotFoundException {
        int dot = name.lastIndexOf('.');
        return findFile(NodeFactory.makeAPIName(NodeFactory.repoSpan, name.substring(0, dot)), name.substring(dot + 1));
    }

    private static String sourceName(GraphNode node) {
        return node.getName().getText() + "." +
               (node instanceof ApiGraphNode ? ProjectProperties.API_SOURCE_SUFFIX : ProjectProperties.COMP_SOURCE_SUFFIX);
    }

    /*
     * The facts of components (ComponentFacts).
     */

    @Override
    public void publish(APIName component, ComponentFacts facts) {
        published.put(component.getText(), facts);
    }

    @Override
    public List<String> facts(APIName reader, APIName api, String key) {
        if (reader.getText().equals(api.getText())) return published.get(reader.getText()).get(key);
        SortedSet<String> of = asked.get(reader.getText());
        if (of == null) asked.put(reader.getText(), of = new TreeSet<String>());
        of.add(api.getText() + " " + key);
        return answer(reader, api, key);
    }

    private List<String> answer(APIName reader, APIName api, String key) {
        APIName component = Linker.whoIsImplementingMyAPI(reader, api);
        ComponentFacts facts = others.get(component.getText());
        if (facts == null) others.put(component.getText(), facts = factsOf(component));
        return facts.get(key);
    }

    /* What the component publishes as its sources stand: what the store has, or what a check of it gives now, which leaves
     * a component with no code yet.  A check reads apis alone, so this ends whatever components use each other. */
    private ComponentFacts factsOf(APIName component) {
        boolean checking = Shell.getTypeChecking();
        FortressRepository outer = Shell.getCurrentInterpreterRepository();
        KindEnv.Opened opened = KindEnv.openedSoFar();
        Shell.setTypeChecking(true);
        try {
            return new GraphRepository(path, cache).ownFacts(component);
        }
        catch (FileNotFoundException e) {
            return ComponentFacts.NONE;
        }
        catch (IOException e) {
            throw new WrappedException(e);
        }
        finally {
            KindEnv.giveBackOpened(opened);
            Shell.setCurrentInterpreterRepository(outer);
            Shell.setTypeChecking(checking);
        }
    }

    private ComponentFacts ownFacts(APIName component) throws IOException {
        phases = PhaseOrder.factsPhaseOrder;
        GraphNode node = null;
        try {
            node = addComponentGraph(component);
            ComponentFacts facts = cache.getFacts(nameInStore(node));
            if (facts != null) return facts;
            Debug.debug(Debug.Type.REPOSITORY, 1, "Checking ", component, " for its facts");
            refreshGraph();
            return published.get(component.getText());
        }
        catch (StaticError e) {
            return refused(node, e);
        }
        catch (ProgramError e) {
            return refused(node, e);
        }
        catch (RuntimeException | Error e) {
            // A failure of the checker itself on that component, which that component's own compile shows. It is no matter of
            // the reader's, which knows the component by its api alone; but a store that cannot be written or a full memory is.
            if (e instanceof ShellException || e instanceof OutOfMemoryError) throw e;
            Debug.debug(Debug.Type.REPOSITORY, 1, "No facts of ", component, ": ", e);
            return ComponentFacts.NONE;
        }
    }

    /* Whether the tree names a type that the checker opened from a value: its bound is not in the tree but in the memory of
     * the check (KindEnv), so that code cannot be made from the kept tree. */
    private static boolean namesOpenedType(Component tree) {
        final boolean[] found = { false };
        tree.accept(new NodeDepthFirstVisitor_void() {
            @Override
            public void forVarTypeOnly(VarType that) {
                if (Formula.isOpenedName(that.getName())) found[0] = true;
            }
        });
        return found[0];
    }

    /* A component that does not pass its check publishes nothing, which the store keeps, so that it is not checked again. */
    private ComponentFacts refused(GraphNode node, Object why) throws IOException {
        Debug.debug(Debug.Type.REPOSITORY, 1, "No facts of ", node, ": ", why);
        if (node == null) return ComponentFacts.NONE;
        ComponentFacts none = ComponentFacts.of(node.getName().getText(), new HashMap<String, List<String>>());
        if (!sourcesChanged(node)) cache.keepFacts(nameInStore(node), none);
        return none;
    }

    private List<ComponentGraphNode> sortComponents(List<ComponentGraphNode> nodes) throws FileNotFoundException {
        Graph<GraphNode> componentGraph = new Graph<GraphNode>(graph, new Fn<GraphNode, Boolean>() {
            @Override
            public Boolean apply(GraphNode g) {
                return g instanceof ComponentGraphNode;
            }
        });

        /* force components that import things to depend on the component
         * that implements that import. This is for syntax abstraction
         * update 6/19/2008: this would prevent separate compilation, so
         * don't set things up this way.
         */
        /*
        for ( GraphNode node : componentGraph.nodes() ){
            ComponentGraphNode comp = (ComponentGraphNode) node;
            for ( GraphNode dependency : graph.dependencies(comp) ){
                if ( dependency instanceof ApiGraphNode ){
                    ComponentGraphNode next = (ComponentGraphNode) componentGraph.find( new ComponentGraphNode( ((ApiGraphNode) dependency).getName() ) );
                    // ComponentGraphNode next = new ComponentGraphNode( ((ApiGraphNode) dependency).getName() );
                    if ( ! next.equals( comp ) ){
                        componentGraph.addEdge( comp, next );
                    }
                }
            }
        }
        */

        if (Debug.isOnFor(2, Debug.Type.REPOSITORY)) {
            Debug.debug(Debug.Type.REPOSITORY, 2, componentGraph.getDebugString());
        }

        List<GraphNode> sorted = componentGraph.sorted();
        List<String> roots = Arrays.asList(roots());
        List<ComponentGraphNode> rest = new ArrayList<ComponentGraphNode>();

        for (GraphNode node : sorted) {
            if (nodes.contains(node) && !roots.contains(node.getName().getText())) rest.add((ComponentGraphNode) node);
        }

        /* force root components to come in front of other things, each after the ones that it depends on, which the
         * list of the roots names after it: what the code generator finds of a component hangs on this order */
        for (String root : roots) {
            for (ComponentGraphNode node : nodes) {
                if (node.getName().getText().equals(root)) rest.add(0, node);
            }
        }

        return rest;
    }

    private AnalyzeResult parseApis(List<ApiGraphNode> these_apis) {

        List<Api> unparsed = Useful.applyToAll(these_apis, new Fn<ApiGraphNode, Api>() {
            @Override
            public Api apply(ApiGraphNode g) {
                Debug.debug(Debug.Type.REPOSITORY, 1, "Parsing API ", g);
                return parseApi(g);
            }
        });

        if (unparsed.size() == 0) return new AnalyzeResult(IterUtil.<StaticError>empty());

        GlobalEnvironment knownApis = new GlobalEnvironment.FromMap(parsedApis(unparsed));
        //         System.err.println("knownApis");
        //         knownApis.print();
        //         System.err.println("end knownApis");

        // Can we exclude non-imported pieces of the api here?


        List<Component> components = new ArrayList<Component>();
        Shell shell = new Shell(this);
        return Shell.analyze(order(), shell.getRepository(),
                             knownApis,
                             unparsed,
                             components,
                             System.currentTimeMillis());
    }

    /* return a parsed API */
    private Api parseApi(ApiGraphNode node) {
        try {
            APIName api_name = node.getName();
            if (foreignJava.definesApi(api_name)) {
                return (Api) foreignJava.fakeApi(api_name).ast();
            } else {
                File fdot = findFile(api_name, ProjectProperties.API_SOURCE_SUFFIX);
                CompilationUnit api = Parser.parseFileConvertExn(fdot);
                if (api instanceof Api) {
                    // Is this a good side-effect?
                    node.setApi((ApiIndex)IndexBuilder.buildCompilationUnitIndex(api,
                                                                                 fdot.lastModified(), true));
                    return (Api) api;
                } else {
                    throw StaticError.make("Unexpected parse of API " + api_name);
                }
            }
        }
        catch (IOException e) {
            throw new WrappedException(e);
        }
    }


    /* find all parsed APIs */
    public Map<APIName, ApiIndex> parsedApis(List<Api> unparsed) {

        Map<APIName, ApiIndex> apis = new BATree<APIName, ApiIndex>(NodeComparator.apiNameComparer);

        for (GraphNode g : graph.nodes()) {
            if (g instanceof ApiGraphNode) {
                ApiGraphNode node = (ApiGraphNode) g;
                if (node.getApi().isSome()) {
                    apis.put(node.getName(), node.getApi().unwrap());
                } else if (foreignJava.definesApi(node.getName())) {
                    apis.put(node.getName(), foreignJava.fakeApi(node.getName()));
                }
            }
        }

        return apis;
    }

    /* take a single component through these phases. */
    private AnalyzeResult parseComponent(Component component, PhaseOrder[] phases) throws StaticError {
        // GlobalEnvironment knownApis = new GlobalEnvironment.FromMap(parsedApis(Collections.<Api>emptyList()));
        //GlobalEnvironment knownApis = new GlobalEnvironment.FromMap(apiResult.apis());
        GlobalEnvironment knownApis = new GlobalEnvironment.FromMap(parsedApis(new ArrayList<Api>()));
        List<Component> components = new ArrayList<Component>();
        components.add(component);
        long now = System.currentTimeMillis();
        Debug.debug(Debug.Type.REPOSITORY, 1, "Parsing ", component, " at ", now);
        //         System.err.println("knownApis");
        //         knownApis.print();
        //         System.err.println("end knownApis");

        Shell shell = new Shell(this);
        asked.remove(component.getName().getText());
        AnalyzeResult result = Shell.analyze(phases, shell.getRepository(), knownApis, new ArrayList<Api>(), components, now);
        Debug.debug(Debug.Type.REPOSITORY, 1, "Shell.analyze for ", component, " done.");
        if (!result.isSuccessful()) {
            throw new MultipleStaticError(result.errors());
        }
        
        return result;
    }

    /* parse a component and run it through syntax expansion, with the grammars of these apis, or where they are null of those
     * that a repository of its own makes */
    private Component syntaxExpand(ComponentGraphNode node, GlobalEnvironment apis) throws FileNotFoundException, IOException {
        Debug.debug(Debug.Type.REPOSITORY, 1, "Expand component ", node);

        APIName api_name = node.getName();
        File file = findFile(api_name, ProjectProperties.COMP_SOURCE_SUFFIX);
        GraphRepository g1 = new GraphRepository(this.path, this.cache);
        /* FIXME: hack to prevent infinite recursion */
        Shell.setCurrentInterpreterRepository(g1);
        Result result;
        try {
            result = Parser.macroParse(file, apis != null ? apis : new GlobalEnvironment.FromRepository(g1), verbose());
            // Result result = FortressParser.parse(file, new GlobalEnvironment.FromRepository(this), verbose());
        }
        finally {
            /* FIXME: hack to prevent infinite recursion */
            Shell.setCurrentInterpreterRepository(this);
        }
        if (result.isSuccessful()) {
            Debug.debug(Debug.Type.REPOSITORY, 1, "Expanded component ", node);
            Iterator<Component> components = result.components().iterator();
            if (components.hasNext()) return components.next();
            throw new ProgramError("Successful parse result was nonetheless empty, file " + file.getCanonicalPath());
        } else throw new ProgramError(result.errors());
    }

    /* add an API to the repository and cache it */
    @Override
    public void addApi(APIName name, ApiIndex definition) {
        ApiGraphNode node = (ApiGraphNode) graph.find(ApiGraphNode.key(name));
        if (node == null) {
            throw new RuntimeException("No such API '" + name + "'");
        } else {
            node.setApi(definition);
            cache.addApi(name, definition);
            // A native-implemented API is not written to a file.
            if (!foreignJava.definesApi(name)) keep(node, definition.ast());
        }
    }

    /* add a component to the repository and cache it */
    @Override
    public void addComponent(APIName name, ComponentIndex definition) {
        ComponentGraphNode node = (ComponentGraphNode) graph.find(ComponentGraphNode.key(name));
        if (node == null) {
            throw new RuntimeException("No such component " + name);
        } else {
            node.setComponent(definition);
            cache.addComponent(name, definition);
            keep(node, definition.ast());
        }
    }

    @Override
    public void deleteComponent(APIName name, boolean andTheFileToo) {
        ComponentGraphNode node = (ComponentGraphNode) graph.find(ComponentGraphNode.key(name));
        if (node != null) {
            cache.deleteComponent(name);
            try {
                if (fingerprints.containsKey(node)) cache.forget(nameInStore(node), andTheFileToo);
            }
            catch (IOException e) {
                // We tried.  Maybe it was never written anyhow.
            }
        }
    }

    @Override
    public ComponentIndex getLinkedComponent(APIName name) throws FileNotFoundException, IOException {
        link = true;
        program = name;
        addRootComponents();
        ComponentIndex node = getComponent(name);
        link = false;
        if (makesCode()) ComponentCode.link(name, linkedTo(name));
        return node;
    }

    /* The component and those that implement the APIs that it names, at any depth, and the root components. */
    private Set<APIName> linkedTo(APIName name) {
        Set<APIName> found = new LinkedHashSet<APIName>();
        Deque<APIName> next = new ArrayDeque<APIName>();
        next.add(name);
        for (String root : roots()) next.add(NodeFactory.makeAPIName(NodeFactory.shellSpan, root));
        while (!next.isEmpty()) {
            APIName component = next.remove();
            GraphNode node = graph.find(ComponentGraphNode.key(component));
            if (node == null || !found.add(component)) continue;
            for (GraphNode api : graph.depends(node))
                if (!foreignJava.definesApi(api)) next.add(Linker.whoIsImplementingMyAPI(component, api.getName()));
        }
        return found;
    }

    private void addRootComponents() throws FileNotFoundException, IOException {
        boolean added = false;
        for (String root : roots()) {
            APIName name = NodeFactory.makeAPIName(NodeFactory.shellSpan, root);
            if (null == graph.find(ApiGraphNode.key(name))) {
                addApiGraph(name);
            }
            // If the API is from import-native, treat it differently than this.
            if (link && null == graph.find(ComponentGraphNode.key(name))) {
                addComponentGraph(name);
            }
            //            ApiGraphNode node = (ApiGraphNode) graph.find(new ApiGraphNode(name));
            //            ComponentGraphNode comp = new ComponentGraphNode(name);
            //            try{
            //                comp.setComponent( cache.getComponent( comp.getName() ) );
            //            } catch ( FileNotFoundException e ){
            //            } catch ( IOException e ){
            //            }
            //            graph.addNode( comp );
            //            graph.addEdge( comp, node );
        }
    }

    @Override
    public void clear() {
        cache.clear();
    }

    private List<APIName> collectApiComprises(Api api) {
        List<APIName> result = new ArrayList<APIName>();

        for (APIName cname : api.getComprises()) {
            result.add(cname);
        }
        return result;
    }

    private List<APIName> collectExplicitImports(CompilationUnit comp) {
        List<APIName> all = new ArrayList<APIName>();

        //APIName comp_name = comp.getName();

        for (Import i : comp.getImports()) {
            Option<String> opt_fl = i.getForeignLanguage();
            boolean isNative = opt_fl.isSome();
            if (isNative && (i instanceof ImportNames)) {
                String fl = opt_fl.unwrap();
                // Conditional overlap with later clause.
                // Handle import of foreign names here.
                // Ought to handle this case by case.
                ImportNames ins = (ImportNames) i;
                if ("java".equalsIgnoreCase(fl)) {
                    /*
                     *  Don't create the API yet; its contents depend on all
                     *  the imports.
                     */
                    foreignJava.processJavaImport(comp, i, ins);

                    // depend on the API name;
                    // "compilation"/"reading" will get the API
                    all.add(ins.getApiName());
                    continue;
                } else if ("fortress".equalsIgnoreCase(fl)) {
                    // do nothing, fall into normal case
                } else {
                    throw StaticError.make("Foreign language " + fl + " not yet handled ", i);
                }
            }

            if (i instanceof ImportedNames) {
                ImportedNames names = (ImportedNames) i;
                all.add(names.getApiName());
            } else { // i instanceof ImportApi
                ImportApi apis = (ImportApi) i;
                for (AliasedAPIName a : apis.getApis()) {
                    all.add(a.getApiName());
                }
            }
        }
        return all;
    }

    private List<APIName> collectComponentImports(Component comp) {
        List<APIName> all = collectExplicitImports(comp);
        return all;
    }

    private List<APIName> collectComponentExports(Component comp) {
        List<APIName> all = new ArrayList<APIName>();

        // System.err.println("collectComponentDependencies for " + comp);
        // System.err.println("with exports " + comp.getExports());
        for (APIName api : comp.getExports()) {
            // System.err.println("Collecting dependency " + api);
            all.add(api);
        }
        return all;
    }

    private List<APIName> collectComponentComprises(Component comp) {
        List<APIName> all = new ArrayList<APIName>();
        for (APIName constituent : comp.getComprises()) {
            all.add(constituent);
        }
        return all;
    }

    private List<APIName> collectComponentDependencies(Component comp) {
        List<APIName> all = collectComponentImports(comp);
        all.addAll(collectComponentExports(comp));
        all.addAll(collectComponentComprises(comp));

        return all;
    }

    private List<APIName> collectApiImports(Api api) {
        List<APIName> all = collectExplicitImports(api);

        return all;
    }

    /* What each source imports, by its place and its content, as this JVM read it. */
    private static final Map<String, CompilationUnit> imports = new HashMap<String, CompilationUnit>();

    private CompilationUnit readCUFor(GraphNode node, String sourceSuffix) throws FileNotFoundException {
        APIName name = node.getName();
        File fdot = findFile(name, sourceSuffix);
        String key;
        try {
            key = fdot + " " + sourceHash(sourceName(node));
        }
        catch (IOException e) {
            throw new WrappedException(e);
        }
        CompilationUnit cu = imports.get(key);
        if (cu == null) imports.put(key, cu = Parser.importCollector(fdot));
        return cu;
    }

    /* walk's tree of a component after its last rewriting, in a folder of its own, under the component's name in the store. */

    private static final CacheBasedRepository rewritten = new CacheBasedRepository(ProjectProperties.INTERPRETER_CACHE_DIR);

    public Component getRewritten(APIName name) {
        try {
            return rewritten.getTree(nameInStore(graph.find(ComponentGraphNode.key(name))));
        }
        catch (IOException e) {
            return null;
        }
    }

    public void addRewritten(APIName name, Component tree) {
        GraphNode node = graph.find(ComponentGraphNode.key(name));
        try {
            if (!sourcesChanged(node)) rewritten.keep(tree, treeFingerprint(node));
        }
        catch (IOException e) {
            throw new ShellException(e);
        }
    }

    /* It's not a library, no point keeping its tree in memory. */
    public void forgetRewritten(APIName name) {
        try {
            rewritten.forget(nameInStore(graph.find(ComponentGraphNode.key(name))), false);
        }
        catch (IOException e) {
            // Then it was never kept.
        }
    }

}
