/*******************************************************************************
    Copyright 2009,2011, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

******************************************************************************/
package com.sun.fortress.compiler.codegen;

import java.io.BufferedOutputStream;
import java.io.FileNotFoundException;
import java.io.FileOutputStream;
import java.io.IOException;
import java.math.BigInteger;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.Comparator;
import java.util.HashMap;
import java.util.HashSet;
import java.util.Iterator;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.jar.JarOutputStream;

import org.objectweb.asm.ClassVisitor;
import org.objectweb.asm.ClassWriter;
import org.objectweb.asm.Label;
import org.objectweb.asm.MethodVisitor;
import org.objectweb.asm.Opcodes;

import scala.Tuple2;

import com.sun.fortress.compiler.GlobalEnvironment;
import com.sun.fortress.compiler.NamingCzar;
import com.sun.fortress.compiler.OverloadSet;
import com.sun.fortress.compiler.WellKnownNames;
import com.sun.fortress.compiler.index.ApiIndex;
import com.sun.fortress.compiler.index.ComponentIndex;
import com.sun.fortress.compiler.index.DeclaredFunction;
import com.sun.fortress.compiler.index.DeclaredMethod;
import com.sun.fortress.compiler.index.FieldGetterMethod;
import com.sun.fortress.compiler.index.FieldGetterOrSetterMethod;
import com.sun.fortress.compiler.index.FieldSetterMethod;
import com.sun.fortress.compiler.index.Function;
import com.sun.fortress.compiler.index.Functional;
import com.sun.fortress.compiler.index.FunctionalMethod;
import com.sun.fortress.compiler.index.HasSelfType;
import com.sun.fortress.compiler.index.Method;
import com.sun.fortress.compiler.index.ParametricOperator;
import com.sun.fortress.compiler.index.TraitIndex;
import com.sun.fortress.compiler.index.TypeConsIndex;
import com.sun.fortress.compiler.index.Variable;
import com.sun.fortress.compiler.nativeInterface.SignatureParser;
import com.sun.fortress.compiler.typechecker.StaticTypeReplacer;
import com.sun.fortress.compiler.typechecker.TypeNormalizer;
import com.sun.fortress.exceptions.CompilerError;
import com.sun.fortress.nodes.APIName;
import com.sun.fortress.nodes.Assignment;
import com.sun.fortress.nodes.ASTNode;
import com.sun.fortress.nodes.AbbreviatedType;
import com.sun.fortress.nodes.AnyType;
import com.sun.fortress.nodes.AsIfExpr;
import com.sun.fortress.nodes.ArrowType;
import com.sun.fortress.nodes.BaseType;
import com.sun.fortress.nodes.Block;
import com.sun.fortress.nodes.BoolArg;
import com.sun.fortress.nodes.BooleanLiteralExpr;
import com.sun.fortress.nodes.BottomType;
import com.sun.fortress.nodes.CaseClause;
import com.sun.fortress.nodes.CaseExpr;
import com.sun.fortress.nodes.Catch;
import com.sun.fortress.nodes.CatchClause;
import com.sun.fortress.nodes.ChainExpr;
import com.sun.fortress.nodes.CharLiteralExpr;
import com.sun.fortress.nodes.Component;
import com.sun.fortress.nodes.CompoundAssignmentInfo;
import com.sun.fortress.nodes.Decl;
import com.sun.fortress.nodes.DimArg;
import com.sun.fortress.nodes.Do;
import com.sun.fortress.nodes.Expr;
import com.sun.fortress.nodes.Fixity;
import com.sun.fortress.nodes.FloatLiteralExpr;
import com.sun.fortress.nodes.FnDecl;
import com.sun.fortress.nodes.FnExpr;
import com.sun.fortress.nodes.FnHeader;
import com.sun.fortress.nodes.FnRef;
import com.sun.fortress.nodes.FunctionalRef;
import com.sun.fortress.nodes.GeneratorClause;
import com.sun.fortress.nodes.Id;
import com.sun.fortress.nodes.IdOrOp;
import com.sun.fortress.nodes.IdOrOpOrAnonymousName;
import com.sun.fortress.nodes.If;
import com.sun.fortress.nodes.IfClause;
import com.sun.fortress.nodes.Import;
import com.sun.fortress.nodes.ImportNames;
import com.sun.fortress.nodes.ImportStar;
import com.sun.fortress.nodes.IntArg;
import com.sun.fortress.nodes.IntBase;
import com.sun.fortress.nodes.IntBinaryOp;
import com.sun.fortress.nodes.IntExpr;
import com.sun.fortress.nodes.IntLiteralExpr;
import com.sun.fortress.nodes.IntRef;
import com.sun.fortress.nodes.IntersectionType;
import com.sun.fortress.nodes.KindOp;
import com.sun.fortress.nodes.Lhs;
import com.sun.fortress.nodes.LValue;
import com.sun.fortress.nodes.LetFn;
import com.sun.fortress.nodes.Link;
import com.sun.fortress.nodes.LocalVarDecl;
import com.sun.fortress.nodes.MethodInfo;
import com.sun.fortress.nodes.MethodInvocation;
import com.sun.fortress.nodes.NamedType;
import com.sun.fortress.nodes.Node;
import com.sun.fortress.nodes.NodeAbstractVisitor_void;
import com.sun.fortress.nodes.ObjectDecl;
import com.sun.fortress.nodes.Op;
import com.sun.fortress.nodes.OpArg;
import com.sun.fortress.nodes.OpExpr;
import com.sun.fortress.nodes.OpRef;
import com.sun.fortress.nodes.Param;
import com.sun.fortress.nodes.Pattern;
import com.sun.fortress.nodes.PatternBinding;
import com.sun.fortress.nodes.PlainPattern;
import com.sun.fortress.nodes.SelfType;
import com.sun.fortress.nodes.StaticArg;
import com.sun.fortress.nodes.StaticParam;
import com.sun.fortress.nodes.StaticParamKind;
import com.sun.fortress.nodes.StringLiteralExpr;
import com.sun.fortress.nodes.SubscriptExpr;
import com.sun.fortress.nodes.Throw;
import com.sun.fortress.nodes.TraitDecl;
import com.sun.fortress.nodes.TraitObjectDecl;
import com.sun.fortress.nodes.TraitSelfType;
import com.sun.fortress.nodes.TraitType;
import com.sun.fortress.nodes.TraitTypeHeader;
import com.sun.fortress.nodes.TraitTypeWhere;
import com.sun.fortress.nodes.Try;
import com.sun.fortress.nodes.TupleExpr;
import com.sun.fortress.nodes.TupleType;
import com.sun.fortress.nodes.Type;
import com.sun.fortress.nodes.TypeArg;
import com.sun.fortress.nodes.TypeOrPattern;
import com.sun.fortress.nodes.TypePattern;
import com.sun.fortress.nodes.Typecase;
import com.sun.fortress.nodes.TypecaseClause;
import com.sun.fortress.nodes.UnitArg;
import com.sun.fortress.nodes.VarDecl;
import com.sun.fortress.nodes.VarRef;
import com.sun.fortress.nodes.VarType;
import com.sun.fortress.nodes.VoidLiteralExpr;
import com.sun.fortress.nodes.While;
import com.sun.fortress.nodes._RewriteFnApp;
import com.sun.fortress.nodes._RewriteFnOverloadDecl;
import com.sun.fortress.nodes_util.ExprFactory;
import com.sun.fortress.nodes_util.Modifiers;
import com.sun.fortress.nodes_util.NodeComparator;
import com.sun.fortress.nodes_util.NodeFactory;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.nodes_util.SourceLoc;
import com.sun.fortress.nodes_util.Span;
import com.sun.fortress.repository.ComponentCode;
import com.sun.fortress.repository.FortressRepository;
import com.sun.fortress.repository.ProjectProperties;
import com.sun.fortress.runtimeSystem.BAlongTree;
import com.sun.fortress.runtimeSystem.InitializedInstanceField;
import com.sun.fortress.runtimeSystem.InitializedStaticField;
import com.sun.fortress.runtimeSystem.Flatten;
import com.sun.fortress.runtimeSystem.InstantiatingClassloader;
import com.sun.fortress.runtimeSystem.MethodInstantiater;
import com.sun.fortress.runtimeSystem.Naming;
import com.sun.fortress.runtimeSystem.RTHelpers;
import com.sun.fortress.scala_src.overloading.MemberOracle;
import com.sun.fortress.scala_src.overloading.OverloadingOracle;
import com.sun.fortress.scala_src.typechecker.CFormula;
import com.sun.fortress.scala_src.typechecker.ExportChecker;
import com.sun.fortress.scala_src.typechecker.Formula;
import com.sun.fortress.scala_src.types.TypeAnalyzer;
import com.sun.fortress.scala_src.types.TypeSchemaAnalyzer;
import com.sun.fortress.scala_src.useful.STypesUtil;
import com.sun.fortress.useful.BASet;
import com.sun.fortress.useful.BATree;
import com.sun.fortress.useful.ConcatenatedList;
import com.sun.fortress.useful.Debug;
import com.sun.fortress.useful.DefaultComparator;
import com.sun.fortress.useful.DeletedList;
import com.sun.fortress.useful.F;
import com.sun.fortress.useful.Fn;
import com.sun.fortress.useful.InsertedList;
import com.sun.fortress.useful.MagicNumbers;
import com.sun.fortress.useful.MultiMap;
import com.sun.fortress.useful.Pair;
import com.sun.fortress.useful.StringHashComparer;
import com.sun.fortress.useful.SwappedList;
import com.sun.fortress.useful.TopSort;
import com.sun.fortress.useful.TopSortItemImpl;
import com.sun.fortress.useful.Useful;

import edu.rice.cs.plt.collect.IndexedRelation;
import edu.rice.cs.plt.collect.Relation;
import edu.rice.cs.plt.tuple.Null;
import edu.rice.cs.plt.tuple.Option;
import edu.rice.cs.plt.tuple.Wrapper;

// Note we have a name clash with org.objectweb.asm.Type
// and com.sun.fortress.nodes.Type.  If anyone has a better
// solution than writing out their entire types, please
// shout out.
public class CodeGen extends NodeAbstractVisitor_void implements Opcodes {

    private static final boolean DEBUG_OVERLOADED_METHOD_CHAINING =
        ProjectProperties.getBoolean("fortress.debug.overloaded.methods", false);
    
    private static final boolean EMIT_ERASED_GENERICS = false;
    private static final boolean OVERLOADED_METHODS = true;

    private static final F<TraitTypeWhere, String> TTWtoString = new F<TraitTypeWhere, String>() {

        @Override
        public String apply(TraitTypeWhere x) {
            if (x.getWhereClause().isSome()) {
                return x.getBaseType().toString() + " where " + x.getWhereClause().unwrap();
            }
            return x.getBaseType().toString();
        }
        
    };

    private final MultiMap<IdOrOp, FunctionalMethod> orphanedFunctionalMethods;
    
    private CodeGenClassWriter cw;
    CodeGenMethodVisitor mv; // Is this a mistake?  We seem to use it to pass state to methods/visitors.
    final String packageAndClassName;
    public String traitOrObjectName; // set to name of current trait or object, as necessary.
    private String springBoardClass; // set to name of trait default methods class, if we are emitting it.
    /* The payload class of the built-in number object whose class is being written, else null. */
    private String payloadObjectSuper;

    /* The opcode that loads a local of the JVM type jvmType, a payload's type. */
    private static int payloadLoadOpcode(String jvmType) {
        switch (jvmType.charAt(0)) {
            case 'J': return LLOAD;
            case 'D': return DLOAD;
            case 'F': return FLOAD;
            case 'L': return ALOAD;
            default: return ILOAD;
        }
    }

    // traitsAndObjects appears to be dead code.
    // private final Map<String, ClassWriter> traitsAndObjects =
    //     new BATree<String, ClassWriter>(DefaultComparator.normal());
    private final TypeAnalyzer typeAnalyzer;
    private final ParallelismAnalyzer pa;
    private final FreeVariables fv;
    private final FreeVarTypes fvt;
    private final Map<IdOrOpOrAnonymousName, MultiMap<Integer, Functional>> topLevelOverloads;
    private final MultiMap<String, Function> exportedToUnambiguous;
    /**
     * Name+sigs that have been "taken" by overloaded functions already emitted.
     * 
     */
    private  NamingCzar.OverloadNames topLevelOverloadedNamesAndSigs;
    /**
     * Names+sigs that have been "taken" by overloaded methods already emitted.
     * This is separate because in the case of functional methods, both may be
     * relevant.
     */
    private  NamingCzar.OverloadNames typeLevelOverloadedNamesAndSigs;

    // lexEnv does not include the top level or object right now, just
    // args and local vars.  Object fields should have been translated
    // to dotted notation at this point, right?  Right?  (No, not.)
    // Actually, you can't; fields are supposed to be in scope in the
    // initializers of later fields, but it is not correct to translate
    // references to them to `self.name` because `self` is not in scope
    // within such initializers.
    private BATree<String, VarCodeGen> lexEnv;
    boolean inATrait = false;
    boolean inAnObject = false;
    boolean inABlock = false;
    private boolean emittingFunctionalMethodWrappers = false;
    public TraitObjectDecl currentTraitObjectDecl = null;

    private boolean fnRefIsApply = false; // FnRef is either apply or closure

    final Component component;
    private final ComponentIndex ci;
    private GlobalEnvironment env;

    /**
     * Some traits and objects end up with initialized static fields as part of
     * their implementation.  They accumulate here, and their initialization
     * is packed into the clinit method.
     * 
     * Null if not in a trait or object scope.
     */
    private List<InitializedStaticField> initializedStaticFields_TO;

    /**
     * The numeral places of this component: those at a program's own type, which the
     * component's class initializes when it loads (numeralSite), and those whose type
     * names a type variable, each held by the class that its code is in
     * (genericNumeralPlace), by the node of each place, so that a place whose code is
     * compiled twice reads one value (placeOf).  One list for the component, shared by
     * every nested code generator.
     */
    private List<NumeralCoercionSite> numeralCoercionSites;
    /* The number of places of a numeral whose type names a type variable, over the component. */
    private int[] genericNumeralPlaces;
    /* The number of tables of calls at an opened size (openedSizeTable), over the component. */
    private int[] openedSizeTables;
    /* The number of task classes named so far (NamingCzar.gensymTaskName), over the component. */
    private int[] taskClasses;
    
    
    /**
     * Collections object instance fields. Their initialization
     * is packed into the init method.
     * 
     * Null if not in an object scope.
     */
    private List<InitializedInstanceField> initializedInstanceFields_O;
    private InstanceFields instanceFields;
    
    private class InstanceFields {
    	private List<VarCodeGen> fields;
    	private List<Type> fieldTypes;
    	private List<Expr> fieldInitializers;
    	
    	public InstanceFields() {
    		fields = new ArrayList<VarCodeGen>();
    		fieldTypes = new ArrayList<Type>();
    		fieldInitializers = new ArrayList<Expr>();
    	}
    	
    	public int size() {
    		return fields.size();
    	}
    	
    	public void put(VarCodeGen field, Expr init) {
    		fields.add(field);
    		fieldTypes.add(field.fortressType);
    		fieldInitializers.add(init);
    	}

		public List<VarCodeGen> getFields() {
			return Collections.unmodifiableList(fields);
		}

		public List<Type> getFieldTypes() {
			return Collections.unmodifiableList(fieldTypes);
		}

		public List<Expr> getFieldInitializers() {
			return Collections.unmodifiableList(fieldInitializers);
		}
    }

    /* The fields of one tuple binding whose right side is no tuple expression of as many
     * elements: the right side's value, a tuple on the stack, gives each field its element. */
    private class TupleBindingFields extends VarCodeGen {
        private final List<VarCodeGen> fields;

        TupleBindingFields(List<VarCodeGen> fields, TupleType type) {
            super("(tuple binding)", type);
            this.fields = fields;
        }

        public void pushValue(CodeGenMethodVisitor mv) {
            throw new CompilerError("The fields of a tuple binding are read one at a time.");
        }

        public void assignValue(CodeGenMethodVisitor mv) {
            TupleType type = (TupleType) fortressType;
            String tuple_desc = NamingCzar.makeTupleDescriptor(type, thisApi(), false);
            String[] element_descs = NamingCzar.makeTupleElementDescriptors(type, thisApi());
            for (int i = 0; i < fields.size(); i++) {
                mv.visitInsn(DUP);
                mv.visitMethodInsn(INVOKEINTERFACE, tuple_desc,
                                   InstantiatingClassloader.TUPLE_TYPED_ELT_PFX + (Naming.TUPLE_ORIGIN + i),
                                   "()" + Naming.internalToDesc(element_descs[i]));
                castTupleElement(type.getElements().get(i), fields.get(i).fortressType);
                fields.get(i).assignValue(mv);
            }
            mv.visitInsn(POP);
        }

        public void outOfScope(CodeGenMethodVisitor mv) {
        }
    }
    
    /**
     * 
     * creates a ClassNameBundle containing java file and name
     * information for the entity represented by id with 
     * the given static type parameters.  Translation
     * data will be harvested if xldata is supplied.
     *  
     * @param id - id of the entity
     * @param original_static_params - list of static type parameters including bounds
     * @param xldata - if not null, static parameters translation data is stored here
     * @return
     */
    public ClassNameBundle new_ClassNameBundle(Id id,
            List<StaticParam> original_static_params,
            Naming.XlationData xldata) {
        String sparams_part =
            NamingCzar.genericDecoration(original_static_params,
                xldata, thisApi());
        return new ClassNameBundle(stemFromId(id, packageAndClassName), sparams_part);
    }


    /* What other components publish, as the repository answers this component. */
    private final NumeralCoercionFold.Facts facts;

    /* The declarations refused so far, shared by every CodeGen of one component. */
    private final Refusals refusals;

    // Create a fresh codegen object for a nested scope.  Technically,
    // we ought to be able to get by with a single lexEnv, because
    // variables ought to be unique by location etc.  But in practice
    // I'm not assuming we have a unique handle for any variable,
    // so we get a fresh CodeGen for each scope to avoid collisions.
    private CodeGen(CodeGen c) {
        this(c, c.typeAnalyzer);
    }

    private CodeGen(CodeGen c, TypeAnalyzer new_ta) {
        this.cw = c.cw;
        this.mv = c.mv;
        this.packageAndClassName = c.packageAndClassName;
        this.traitOrObjectName = c.traitOrObjectName;
        this.springBoardClass = c.springBoardClass;
        this.payloadObjectSuper = c.payloadObjectSuper;

        this.typeAnalyzer = new_ta;
        this.pa = c.pa;
        this.fv = c.fv;
        this.fvt = c.fvt;
        this.topLevelOverloads = c.topLevelOverloads;
        this.typeLevelOverloadedNamesAndSigs = c.typeLevelOverloadedNamesAndSigs;
        this.exportedToUnambiguous = c.exportedToUnambiguous;
        this.topLevelOverloadedNamesAndSigs = c.topLevelOverloadedNamesAndSigs;
        this.typeLevelOverloadedNamesAndSigs = c.typeLevelOverloadedNamesAndSigs;

        this.lexEnv = new BATree<String,VarCodeGen>(c.lexEnv);
        this.localFunctionNames = c.localFunctionNames;
        this.closureClassNames = c.closureClassNames;

        this.inATrait = c.inATrait;
        this.inAnObject = c.inAnObject;
        this.inABlock = c.inABlock;
        this.emittingFunctionalMethodWrappers = c.emittingFunctionalMethodWrappers;
        this.currentTraitObjectDecl = c.currentTraitObjectDecl;
        
        this.initializedStaticFields_TO = c.initializedStaticFields_TO;
        this.initializedInstanceFields_O = c.initializedInstanceFields_O;
        this.numeralCoercionSites = c.numeralCoercionSites;
        this.genericNumeralPlaces = c.genericNumeralPlaces;
        this.openedSizeTables = c.openedSizeTables;
        this.taskClasses = c.taskClasses;
      
        this.component = c.component;
        this.ci = c.ci;
        this.env = c.env;
        this.orphanedFunctionalMethods = c.orphanedFunctionalMethods;
        this.receivedFnRef = c.receivedFnRef;
        this.receivedArrow = c.receivedArrow;
        this.rewrittenSets = c.rewrittenSets;
        this.facts = c.facts;
        this.refusals = c.refusals;
    }

    public CodeGen(Component c,
                   TypeAnalyzer ta, ParallelismAnalyzer pa, FreeVariables fv,
                   FreeVarTypes fvt, ComponentIndex ci, GlobalEnvironment env,
                   final FortressRepository repository) {
        component = c;
        facts = (api, key) -> repository.facts(component.getName(), NodeFactory.makeAPIName(NodeFactory.repoSpan, api), key);
        refusals = new Refusals();
        rewrittenSets = new HashMap<String, RewrittenSet>();
        localFunctionNames = new HashSet<String>();
        closureClassNames = new HashSet<String>();
        numeralCoercionSites = new ArrayList<NumeralCoercionSite>();
        genericNumeralPlaces = new int[1];
        openedSizeTables = new int[1];
        taskClasses = new int[1];
        packageAndClassName = NamingCzar.javaPackageClassForApi(c.getName());
        JarOutputStream jos;
        try {
            jos = new JarOutputStream(new BufferedOutputStream( new FileOutputStream(ComponentCode.inTheMaking(c.getName()))));
        } catch (FileNotFoundException e) {
            throw new RuntimeException(e);
        } catch (IOException e) {
            throw new RuntimeException(e);
        }
        this.typeAnalyzer = ta;
        this.pa = pa;
        this.fv = fv;
        this.fvt = fvt;
        this.ci = ci;
        this.exportedToUnambiguous = new MultiMap<String, Function> ();
        this.orphanedFunctionalMethods = new MultiMap<IdOrOp, FunctionalMethod>(NodeComparator.idOrOpComparer);
        this.cw = new CodeGenClassWriter(ClassWriter.COMPUTE_FRAMES, jos);
        cw.visitSource(NodeUtil.getSpan(c).begin.getFileName(), null);
        boolean exportsExecutable = false;
        boolean exportsDefaultLibrary = false;
        

        /*
         * Find every exported name, and make an entry mapping name to
         * API declarations, so that unambiguous names from APIs can
         * also be emitted.
         * 
         * However, it looks like this information is currently unused.
         */
        List<APIName> exports = c.getExports();
        for (APIName apiname:exports) {
            if ( WellKnownNames.exportsMain(apiname.getText()) )
                exportsExecutable = true;
            if ( WellKnownNames.exportsDefaultLibrary(apiname.getText()) )
                exportsDefaultLibrary = true;
            ApiIndex api_index = env.api(apiname);
            Relation<IdOrOpOrAnonymousName, Function> fns = api_index.functions();
            for (IdOrOpOrAnonymousName name : fns.firstSet()) {
                if (name instanceof IdOrOp) {
                    Set<Function> defs = fns.matchFirst(name);
                    for (Function def : defs) {
                        IdOrOpOrAnonymousName ua_name = def.unambiguousName();
                        if (ua_name instanceof IdOrOp) {
                            IdOrOp ioo_name = (IdOrOp) name;
                            IdOrOp ioo_ua_name = (IdOrOp) ua_name;
                            if (! ioo_name.equals(ioo_ua_name)) {
                                // Add mapping ioo_name -> def to MultiMap
                                exportedToUnambiguous.putItem(
                                        ioo_name.getText(),
                                        def);
                            }
                        }
                    }
                }
            }
        }

        
        Relation<IdOrOpOrAnonymousName, Function> augmentedFunctions =
            new IndexedRelation<IdOrOpOrAnonymousName, Function>(false);
        
        augmentedFunctions.addAll(ci.functions());
        
        /*
         * Need to spot defined (not abstract) functional methods 
         * from supertraits where opr-parameterization changes
         * the name of the method.  The parameter-named method
         * should NOT appear in top-level functions; the translated
         * method SHOULD.  As an overload, it only needs to be typed
         * with the subtypes that have no opr parameters. 
         */
        Map<Id, TypeConsIndex> some_traits = ci.typeConses();
        /* Use this to avoid creating duplicate overloaded methods.
         * Note that we have to be careful about Java representations
         * of types; when self-types are involved, the naively computed
         * Java representations of two "Fortress-equal" types may not
         * match, which can lead to verify errors.
         * 
         * Ideally, we want to use the more-Java-generic static signature
         * (which is more likely to match and not fail verification)
         * but use the tighter for dynamic tests.
         */
        OverloadingOracle oa = new OverloadingOracle(ta);
        for (Map.Entry<Id,TypeConsIndex> ent : some_traits.entrySet()) {
            TypeConsIndex tci = ent.getValue();
            Id id = ent.getKey();
            List <StaticParam>  tci_sps = tci.staticParameters();
            if (! staticParamsIncludeOpr(tci_sps)) {
                TraitObjectDecl tci_decl = (TraitObjectDecl) tci.ast();
                /* The methods that the type inherits are those that its class dispatches among (dumpOverloadedMethodChaining). */
                TypeAnalyzer tci_ta = STypesUtil.analyzerInside(tci_decl.getHeader(), typeAnalyzer);
                Relation<IdOrOpOrAnonymousName, scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>
		    toConsider = STypesUtil.properlyInheritedMethodsNotIdenticallyCovered(id, tci_ta);
                /* This tci has no opr params; we need 
                 * to look at all the functional methods
                 * that it inherits, and if any of them come
                 * from traits with opr params, and if
                 * their name is one of those opr params,
                 * and if this trait/object does not define
                 * that same method itself, then we need
                 * to note the need for such a functional
                 * method, both for its declaration and for
                 * purposes of overloading.
                 */
                for (edu.rice.cs.plt.tuple.Pair<IdOrOpOrAnonymousName,
                        scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>
                assoc : toConsider) {
                    IdOrOpOrAnonymousName n = assoc.first();
                    scala.Tuple3<Functional, StaticTypeReplacer, TraitType> tup = assoc.second();
                    
                    Functional fnl = tup._1();
                    if (! (fnl instanceof FunctionalMethod))
                        continue;
                    StaticTypeReplacer inst = tup._2();
                    TraitType tupTrait = tup._3();
                    
                    IdOrOp nn = (IdOrOp) (inst.replaceIn(n));
                    
                    if (! n.equals(nn)) {
                        FunctionalMethod fm = (FunctionalMethod) fnl;
                        FnDecl new_fm_ast = (FnDecl) fm.ast().accept(inst);
                        FunctionalMethod new_fm = new FunctionalMethod(new_fm_ast,
                                tci_decl, tci_sps);
                        // Filter out functions already defined in the overload.
                        boolean duped = false;
                        Set<? extends Functional> defs = augmentedFunctions.matchFirst(nn);
                        for (Functional af : defs) {
                            if (oa.lteq(af, new_fm) && oa.lteq(new_fm, af)) {
                                duped = true;
                                break;
                            }
                        }

                        if (! duped) {
                            // System.err.println("Found orphaned functional method " + nn);
                            augmentedFunctions.add(nn, new_fm);
                            orphanedFunctionalMethods.putItem(id, new_fm);
                        }
                    }
                }
               
            }
        }
        
        this.topLevelOverloads =
            sizePartitionedOverloads(augmentedFunctions);

        this.topLevelOverloadedNamesAndSigs = new NamingCzar.OverloadNames();
        this.lexEnv = new BATree<String,VarCodeGen>(StringHashComparer.V);
        this.env = env;


        String extendedJavaClass =
            exportsExecutable ? NamingCzar.fortressBaseTask :
                                NamingCzar.fortressComponent ;

        cw.visit(InstantiatingClassloader.JVM_BYTECODE_VERSION, ACC_PUBLIC + ACC_SUPER,
                 packageAndClassName, null, extendedJavaClass,
                 null);

        debug( "Compile: Compiling ", packageAndClassName );

        // Always generate the init method
        basicInitMethod(extendedJavaClass);
        // If this component exports an executable API,
        // generate a main method.
        if ( exportsExecutable ) {
            generateMainMethod();
        }
    }
    


    private boolean staticParamsIncludeOpr(List<StaticParam> sps) {
        for (StaticParam sp : sps) {
            if (sp.getKind() instanceof KindOp)
                return true;
        }
        return false;
    }


    // We need to expose this because nobody else helping CodeGen can
    // understand unqualified names (esp types) without it!
    public APIName thisApi() {
        return ci.ast().getName();
    }

    /** Factor out method call path so that we do it right
        everywhere we invoke a dotted method of any kind. */
    private void methodCall(IdOrOp method,
                            TraitType receiverType,
                            Type domainType, Type rangeType) {       
        String sig = NamingCzar.jvmSignatureFor(domainType, rangeType, thisApi());
        String methodName = method.getText();
        methodCall(methodName, receiverType, sig);
    }
    
    /** Factor out method call path so that we do it right
        everywhere we invoke a dotted method of any kind.
        Here, we either know the Strings already for name and signature,
        or they could not easily be encoded into AST anyway.
    */
    private void methodCall(String methodName,
            TraitType receiverType,
            String sig) {
        int opcode;
        if (typeAnalyzer.typeCons(receiverType.getName()).ast() instanceof TraitDecl &&
                !NamingCzar.fortressTypeIsSpecial(receiverType, thisApi())) {
            opcode = INVOKEINTERFACE;
        } else {
            opcode = INVOKEVIRTUAL;
        }
        /* A payload object's methods are its class's, which descriptors do not name:
           they name its payload class.  The receiver was cast to it (castReceiver). */
        String methodClass = NamingCzar.payloadObjectClass(receiverType, thisApi());
        if (methodClass == null)
            methodClass = NamingCzar.jvmTypeDesc(receiverType, thisApi(), Flatten.Role.CLASS);
        mv.visitMethodInsn(opcode, methodClass, methodName, sig);
    }

    private void generateMainMethod() {

        // We generate two methods.  First a springboard static main()
        // method that creates an instance of the class we are
        // generating, and then invokes the runExecutable(...) method
        // on that instance---this is RTS code that sets up
        // command-line argument access and initializes the work
        // stealing infrastructure.
        //
        // The second method is the compute() method, which is invoked
        // by the work stealing infrastructure after it starts up, and
        // simply calls through to the static run() method that must
        // occur in this component.  Without this little trampoline,
        // we need to special case the run() method during code
        // generation and the result is not reentrant (ie if we call
        // run() recursively we lose).

        mv = cw.visitCGMethod(ACC_PUBLIC + ACC_STATIC, NamingCzar.SPRINGBOARD_NAME,
                            NamingCzar.SPRINGBOARD_DESC, null, null);
        mv.visitCode();

        // new packageAndClassName()
        mv.visitTypeInsn(NEW, NamingCzar.fortressTaskRunnerGroup);
        mv.visitInsn(DUP);
        mv.visitMethodInsn(INVOKESTATIC, NamingCzar.fortressBaseTask, "getNumThreads", "()I");
        mv.visitMethodInsn(INVOKESPECIAL, NamingCzar.fortressTaskRunnerGroup,
                           "<init>",
                           "(I)V");

        mv.visitTypeInsn(NEW, packageAndClassName);
        mv.visitInsn(DUP);        
        mv.visitMethodInsn(INVOKESPECIAL, packageAndClassName,
                           "<init>",
                           "()V");
        mv.visitMethodInsn(INVOKEVIRTUAL, 
                           NamingCzar.fortressTaskRunnerGroup,                           
                           "invoke",
                           "(Ljava/util/concurrent/ForkJoinTask;)Ljava/lang/Object;");
        mv.visitInsn(POP);
        
        voidEpilogue();

        mv = cw.visitCGMethod(ACC_PUBLIC, "compute",
                             Naming.voidToVoid, null, null);
         mv.visitCode();

         mv.visitVarInsn(ALOAD, mv.getThis());
         mv.visitMethodInsn(INVOKESTATIC, NamingCzar.fortressBaseTask, "setTask", "(" + NamingCzar.descFortressBaseTask + ")V");

         mv.visitVarInsn(ALOAD, mv.getThis());
         // Call through to static run method in this component.
         mv.visitMethodInsn(INVOKESTATIC, packageAndClassName, "run",
                            NamingCzar.voidToFortressVoid);
         // Discard the FVoid that results
         mv.visitInsn(POP);
         mv.visitVarInsn(ALOAD, mv.getThis());
         mv.visitMethodInsn(INVOKEVIRTUAL, NamingCzar.fortressBaseTask, "printStatistics", "()V");
         voidEpilogue();
    }

    private void cgWithNestedScope(ASTNode n) {
        CodeGen cg = new CodeGen(this);
        n.accept(cg);
    }

    private void addLocalVar( VarCodeGen v ) {
        debug("addLocalVar ", v);
        lexEnv.put(v.getName(), v);
    }

    private void addStaticVar( VarCodeGen v ) {
        debug("addStaticVar ", v);
        lexEnv.put(v.getName(), v);
    }

    private VarCodeGen addParam(Param p) {
        VarCodeGen v =
            new VarCodeGen.ParamVar(p.getName(), NamingCzar.paramType(p), this);
        addLocalVar(v);
        return v;
    }

    private VarCodeGen addSelf() {
        Id tid = (Id)currentTraitObjectDecl.getHeader().getName();
        Id id = NodeFactory.makeId(NodeUtil.getSpan(tid), "self");
        Type t = STypesUtil.declToTraitType(currentTraitObjectDecl);
        VarCodeGen v = new VarCodeGen.ParamVar(id, t, this);
        addLocalVar(v);
        return v;
    }

    // Always needs context-sensitive null handling anyway.  TO FIX.
    // private VarCodeGen getLocalVar( ASTNode ctxt, IdOrOp nm ) {
    //     VarCodeGen r = getLocalVarOrNull(nm);
    //     if (r==null) return throw sayWhat(ctxt, "Can't find lexEnv mapping for local var");
    //     return r;
    // }

    private VarCodeGen getLocalVarOrNull( IdOrOp nm ) {
        debug("getLocalVar: ", nm);
        VarCodeGen r = lexEnv.get(NamingCzar.idOrOpToString(nm));
        if (r != null)
            debug("getLocalVar:", nm, " VarCodeGen = ", r, " of class ", r.getClass());
        else
            debug("getLocalVar:", nm, " VarCodeGen = null");
        return r;
    }

    private VarCodeGen getLocalVarOrNull( IdOrOp nm, List<StaticArg> lsargs) {
        debug("getLocalVar: ", nm);
        String s = VarCodeGen.varCGName(nm, lsargs);
        VarCodeGen r = lexEnv.get(s);

        if (r != null)
            debug("getLocalVar:", nm, " VarCodeGen = ", r, " of class ", r.getClass());
        else
            debug("getLocalVar:", nm, " VarCodeGen = null");
        return r;
    }


    /**
     * @param nm
     * @param lsargs
     * @return
     */

    public static void popAll(MethodVisitor mv, int onStack) {
        if (onStack == 0) return;
        for (; onStack > 1; onStack -= 2) {
            mv.visitInsn(POP2);
        }
        if (onStack==1) {
            mv.visitInsn(POP);
        }
    }

    private void dumpTraitDecls(List<Decl> decls) {
        debug("dumpDecls", decls);
        EachDeclaration each = new EachDeclaration();
        for (Decl d : decls) {
            each.accepts(d, g -> {
                if (d instanceof FnDecl) d.accept(g);
                else if (!(d instanceof VarDecl))
                    throw g.sayWhat(d);
            });
        }
        each.end();
    }

    /**
     * 
     * Generate a an instance method forwarding calls from fromTrait.fnl to
     * the static method toTrait.fnl.
     * 
     * @param from_fnl
     * @param inst
     * @param toTrait
     * @param fromTrait
     */
    private void generateForwardingFor(Functional from_fnl, StaticTypeReplacer inst,
            TraitType fromTrait, TraitType toTrait) {
        generateForwardingFor(from_fnl, from_fnl, false, inst, fromTrait, toTrait, false);
    }
    private void generateForwardingFor(Functional from_fnl, Functional to_fnl, boolean forward_to_non_overload,
            StaticTypeReplacer inst, TraitType fromTrait, TraitType toTrait, boolean narrowing) {
        generateForwardingFor(from_fnl, to_fnl, forward_to_non_overload, inst, inst, fromTrait, toTrait, narrowing);
    }

    /*
     * The same, where to_inst, in place of inst, gives the instance of to_fnl's types: null
     * where to_fnl is a declaration of the current trait or object itself, whose types name
     * its own static parameters, as its class does.  inst names the parent's static
     * parameters, so applied to such a declaration it replaces one of the type's own
     * parameters that has a parent's parameter's name.
     */
    private void generateForwardingFor(Functional from_fnl, Functional to_fnl, boolean forward_to_non_overload,
            StaticTypeReplacer inst, StaticTypeReplacer to_inst, TraitType fromTrait, TraitType toTrait,
            boolean narrowing) {
        debug("generateForwarding: from ", from_fnl, " to ", to_fnl);
        IdOrOp name = from_fnl.name();
        if (!(from_fnl instanceof HasSelfType))
            throw sayWhat(name, " method "+from_fnl+" doesn't appear to have self type.");
        HasSelfType st = (HasSelfType)from_fnl;
        int selfIndex = st.selfPosition();
        List<Param> from_params = from_fnl.parameters();
        List<Param> to_params = to_fnl.parameters();
        int arity = from_params.size();
        
        
        String receiverClass = NamingCzar.jvmTypeDesc(toTrait, component.getName(), Flatten.Role.INTERFACE) +
        NamingCzar.springBoard;
        
        boolean isObject = springBoardClass == null;
        
        if (typeAnalyzer.equiv(toTrait,fromTrait)) {
            receiverClass = springBoardClass;                
            if (narrowing) {
                // Might be wrong for traits
                receiverClass = NamingCzar.jvmTypeDesc(toTrait, component.getName(), Flatten.Role.INTERFACE);
            }
        }

        List<StaticParam> static_parameters = from_fnl.staticParameters();
        String mname;
        if (static_parameters.size() > 0) {
            // TODO must check this name for the narrowing case
            mname = genericMethodName(from_fnl, selfIndex);
            String sig = genericMethodClosureFinderSig;
            arity = 3; // Magic number
            // TODO This could be bogus, but for now, let's try it.
            String from_name = NamingCzar.ownName(mname, forward_to_non_overload);
            InstantiatingClassloader.forwardingMethod(cw, from_name, ACC_PUBLIC,
						      0,   // ZERO is also a magic number
                    receiverClass, mname + Naming.GENERIC_METHOD_FINDER_SUFFIX_IN_TRAIT, INVOKESTATIC,
                    sig, sig, arity, false, null);
        } else {
            Type fromReturnType = (from_fnl.getReturnType().unwrap());
            Type toReturnType =   (to_fnl.getReturnType().unwrap());
            Type fromParamType =  (NodeUtil.getParamType(from_params, NodeUtil.getSpan(name)));
            Type toParamType =    (NodeUtil.getParamType(to_params, NodeUtil.getSpan(name)));
            
            // Think inst is unnecessary for self-forwarding
            if (inst != null) {
                fromReturnType = inst.replaceIn(fromReturnType);
                fromParamType = paramTypeAtInstance(fromParamType, inst);
            }
            if (to_inst != null) {
                toReturnType = to_inst.replaceIn(toReturnType);
                toParamType = paramTypeAtInstance(toParamType, to_inst);
            }
            
            String from_sig = NamingCzar.jvmSignatureFor(
                    fromParamType,
                    NamingCzar.jvmTypeDesc(fromReturnType, component.getName(), Flatten.Role.RESULT),
                    narrowing ? -1 : 0,
                    toTrait, // TODO should this be fromTrait?  It worked when it was not.
                    component.getName());
            
            String to_sig = NamingCzar.jvmSignatureFor(
                    toParamType,
                    NamingCzar.jvmTypeDesc(toReturnType, component.getName(), Flatten.Role.RESULT),
                    narrowing ? -1 : 0,
                    toTrait,
                    component.getName());
            
            if (selfIndex != Naming.NO_SELF) {
                // TODO Buggy if narrowing self and not-self
                from_sig = Naming.removeNthSigParameter(from_sig, narrowing ? selfIndex : selfIndex+1);
                to_sig = Naming.removeNthSigParameter(to_sig, narrowing ? selfIndex : selfIndex+1);
                mname = Naming.fmDottedName(singleName(name), selfIndex);
            } else {
                mname = singleName(name); // What about static params?
                /* Each JVM parameter of from_sig, with self, which where not narrowing
                 * it holds first: a method whose one parameter is a tuple takes its
                 * elements, one JVM parameter each. */
                arity = new SignatureParser(from_sig).getJVMArguments().size() + (narrowing ? 1 : 0);
            }
            String from_name = NamingCzar.ownName(mname, forward_to_non_overload);
            /* The signature of the instance method: where not narrowing, from_sig is the
             * static body's, self first, whatever the position of self in the declaration. */
            String actual_from_sig =
                Naming.removeNthSigParameter(from_sig, st instanceof DeclaredMethod || !narrowing ? 0 : selfIndex);
            boolean already_emitted_as_overload = typeLevelOverloadedNamesAndSigs != null &&
                typeLevelOverloadedNamesAndSigs.takes(NamingCzar.OverloadNames.method(from_name, actual_from_sig));
            
            if (already_emitted_as_overload) {
                /* The type's dispatch method takes from_name at actual_from_sig: no forwarder. */
            }
            else if (narrowing && selfIndex == Naming.NO_SELF &&
                     takesTupleBoxed(fromParamType) && toParamType instanceof TupleType &&
                     !takesTupleBoxed(toParamType))
                /* The method that the generic trait declares over a type parameter takes the
                 * tuple of the instance as one value; the body below takes its elements. */
                tupleElementsBridge(from_name, from_sig,
                        (TupleType) ((TupleType) fromParamType).getElements().get(0),
                        receiverClass, mname, isObject ? INVOKEVIRTUAL : INVOKEINTERFACE, to_sig);
            else if (narrowing && selfIndex == Naming.NO_SELF && to_params.size() == 1 &&
                     fromParamType instanceof TupleType && !takesTupleBoxed(fromParamType) &&
                     !(toParamType instanceof TupleType))
                /* An override whose one parameter's type, as Any, holds the tuple of the
                 * overridden method's parameters: the body takes that tuple as one value. */
                tupleMakingBridge(from_name, from_sig, (TupleType) fromParamType,
                        receiverClass, mname, isObject ? INVOKEVIRTUAL : INVOKEINTERFACE, to_sig);
            else
                InstantiatingClassloader.forwardingMethod(cw, from_name, ACC_PUBLIC, 0,
                    receiverClass, mname, narrowing ? (isObject ? INVOKEVIRTUAL : INVOKEINTERFACE ): INVOKESTATIC,
                            from_sig, to_sig, narrowing ? null : from_sig, arity, true, null,
                                    toReturnType instanceof BottomType);

        }
        
    }

    /*
     * A method's JVM parameters follow its declaration.  Where its one parameter's declared
     * type is a tuple type, it takes the tuple's elements, one JVM parameter each, and its body
     * makes the tuple again (addParams); any other parameter is one JVM parameter.  So a
     * parameter whose declared type names a type parameter is one JVM parameter at every
     * instance, a tuple among them, as the generic trait's interface declares it.
     *
     * The parameter type from which jvmSignatureFor computes a method's JVM parameters at the
     * instance inst, from its declared parameter type: the instance, except where the method's
     * one parameter has a declared type that is no tuple type and the instance is a tuple.
     * There the instance stands as the one element of a tuple, which jvmSignatureFor gives
     * as one JVM parameter, the boxed tuple.
     */
    private static Type paramTypeAtInstance(Type declared, StaticTypeReplacer inst) {
        return paramTypeAtInstance(declared, inst.replaceIn(declared));
    }

    /* The same, from the instance t of the declared parameter type. */
    private static Type paramTypeAtInstance(Type declared, Type t) {
        if (!(declared instanceof TupleType) && t instanceof TupleType && !NodeUtil.isVoidType(t))
            return NodeFactory.makeTupleType(NodeUtil.getSpan(t), Useful.list(t));
        return t;
    }

    /* Whether paramTypeAtInstance made t the one boxed tuple of its method's JVM parameters. */
    private static boolean takesTupleBoxed(Type t) {
        return t instanceof TupleType && ((TupleType) t).getElements().size() == 1 &&
            ((TupleType) t).getElements().get(0) instanceof TupleType;
    }

    /*
     * Whether the dotted method func, which shadows the dotted method super_func at the
     * instance super_inst, takes as separate JVM parameters the elements of the tuple that
     * super_func takes as one value there.
     */
    private static boolean joinsTupleElements(Functional super_func, StaticTypeReplacer super_inst,
                                              Functional func) {
        if (func == null || !super_func.staticParameters().isEmpty() || !func.staticParameters().isEmpty())
            return false;
        if (!(super_func instanceof HasSelfType) || ((HasSelfType) super_func).selfPosition() != Naming.NO_SELF ||
            !(func instanceof HasSelfType) || ((HasSelfType) func).selfPosition() != Naming.NO_SELF)
            return false;
        Span span = NodeUtil.getSpan(super_func.name());
        Type from = paramTypeAtInstance(NodeUtil.getParamType(super_func.parameters(), span), super_inst);
        Type to = NodeUtil.getParamType(func.parameters(), span);
        return takesTupleBoxed(from) && to instanceof TupleType && !NodeUtil.isVoidType(to) && !takesTupleBoxed(to);
    }

    /*
     * An instance method thisName, of the signature thisSig whose one parameter is a tuple of
     * the type tuple, that calls fwdName of fwdClass on self with the tuple's elements, one JVM
     * parameter each, and answers its result: the bridge from a method that a generic trait
     * declares over a type parameter, at an instance that makes the parameter a tuple, to the
     * body that a type below it gives at the tuple type.
     */
    private void tupleElementsBridge(String thisName, String thisSig, TupleType tuple,
                                     String fwdClass, String fwdName, int fwdOp, String fwdSig) {
        MethodVisitor bmv = cw.visitMethod(ACC_PUBLIC, thisName, thisSig, null, null);
        bmv.visitCode();
        bmv.visitVarInsn(ALOAD, 0);
        bmv.visitVarInsn(ALOAD, 1);
        pushTupleElements(bmv, NamingCzar.jvmTypeDesc(tuple, thisApi(), Flatten.Role.CLASS));
        bmv.visitMethodInsn(fwdOp, fwdClass, fwdName, fwdSig);
        String returned = Naming.sigRet(thisSig);
        if (!returned.equals(Naming.sigRet(fwdSig)) ||
            returned.startsWith(Naming.TUPLE_OX) || returned.startsWith(Naming.ARROW_OX))
            InstantiatingClassloader.generalizedCastTo(bmv, returned);
        bmv.visitInsn(ARETURN);
        bmv.visitMaxs(Naming.ignoredMaxsParameter, Naming.ignoredMaxsParameter);
        bmv.visitEnd();
    }

    /*
     * The other way: an instance method thisName, of the signature thisSig whose parameters are
     * the elements of a tuple of the type tuple, or none where tuple is the void type, that
     * makes the tuple, calls fwdName of fwdClass on self with it as one value, and answers its
     * result.
     */
    private void tupleMakingBridge(String thisName, String thisSig, TupleType tuple,
                                   String fwdClass, String fwdName, int fwdOp, String fwdSig) {
        MethodVisitor bmv = cw.visitMethod(ACC_PUBLIC, thisName, thisSig, null, null);
        bmv.visitCode();
        bmv.visitVarInsn(ALOAD, 0);
        if (NodeUtil.isVoidType(tuple))
            pushVoid(bmv);
        else {
            for (int i = 1; i <= Flatten.parameterCount(thisSig); i++)
                bmv.visitVarInsn(ALOAD, i);
            makeTupleOfSpecifiedType(bmv, tuple);
        }
        bmv.visitMethodInsn(fwdOp, fwdClass, fwdName, fwdSig);
        String returned = Naming.sigRet(thisSig);
        if (!returned.equals(Naming.sigRet(fwdSig)))
            InstantiatingClassloader.generalizedCastTo(bmv, returned);
        bmv.visitInsn(ARETURN);
        bmv.visitMaxs(Naming.ignoredMaxsParameter, Naming.ignoredMaxsParameter);
        bmv.visitEnd();
    }

    /*
     * Replaces the boxed tuple of the class tupleName on the stack by its elements, in order,
     * each cast to its own type: the JVM parameters of a method that takes the tuple spread
     * (Flatten).  The bridges above and the dispatch method's tuple arms (OverloadSet) emit it.
     */
    public static void pushTupleElements(MethodVisitor mv, String tupleName) {
        List<String> elements = Flatten.tupleElements(tupleName);
        int n = elements.size();
        for (int k = 0; k < n; k++) {
            String e = elements.get(k);
            String m = InstantiatingClassloader.TUPLE_TYPED_ELT_PFX + (k + Naming.TUPLE_ORIGIN);
            if (k < n-1) mv.visitInsn(DUP);
            mv.visitMethodInsn(INVOKEINTERFACE, tupleName, m, "()" + Naming.internalToDesc(e));
            InstantiatingClassloader.generalizedCastTo(mv, Naming.internalToType(e));
            if (k < n-1) mv.visitInsn(SWAP);
        }
    }


    /**
      Fortress objects, compiled into classes, will class-inherit default methods
      defined in the first trait they extend (they are compiled to extend its
      trait default methods, which are in a class), but not default methods
      defined in subsequent extended traits.

      To fix this forwarding methods are added to the object to call the
      non-inherited default methods (where appropriate, meaning not defined
      in either the object itself or an earlier trait).

      Forwarding methods are also added to the compiled default-trait-methods
      classes, so that if they are inherited, they will supply all the necessary
      methods, and to ensure that the forwarding analysis is entirely local
      (that is, this trait/object, its first extended trait, and subsequent
      extended traits).

      includeCurrent is true for traits.  default-trait-method bodies are static,
      but instance methods are required for inheritance and dispatch.  For traits,
      in order to inherit the own (current) default methods, instance-to-static
      forwarding methods must be also be added.

      The conditions for adding a forwarding method are:

          1) Inherited through the second and subsequent supertraits -OR-
             includeCurrent and defined in the current trait.

          2) Are not also inherited through the first supertrait
             (due to joins in type hierarchy)

          3) Are not overridden by a method in the present trait or object
          
     Note the assumption that trait inheritance is normalized.
     If "A extends {B,C}" has been normalized,
     then B does not extend C and C does not extend B.
     That is, the extends clause is minimal.
     (There may be some issues with normalized inheritance and
      comprises clauses.)
    */
    /*
     * The methods that dumpMethodChaining considers, in the order in which it writes their
     * forwarders: by name, then by the declaration as it prints (its static parameters, its
     * parameters and its return type), then by the type that declares it, then by its line and
     * column.  The relation iterates in the order of its tuples' hashes, which add each
     * Functional's identity hash, so that two compiles of one source wrote a class's methods
     * in two orders (R-996).  The sort is stable, and reads no identity hash and no absolute path.
     */
    private static List<edu.rice.cs.plt.tuple.Pair<IdOrOpOrAnonymousName, scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>>
        inWrittenOrder(Relation<IdOrOpOrAnonymousName, scala.Tuple3<Functional, StaticTypeReplacer, TraitType>> methods) {
        List<edu.rice.cs.plt.tuple.Pair<IdOrOpOrAnonymousName, scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>> out =
            new ArrayList<edu.rice.cs.plt.tuple.Pair<IdOrOpOrAnonymousName, scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>>();
        for (edu.rice.cs.plt.tuple.Pair<IdOrOpOrAnonymousName, scala.Tuple3<Functional, StaticTypeReplacer, TraitType>> m : methods)
            out.add(m);
        Collections.sort(out, new Comparator<edu.rice.cs.plt.tuple.Pair<IdOrOpOrAnonymousName, scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>>() {
            public int compare(edu.rice.cs.plt.tuple.Pair<IdOrOpOrAnonymousName, scala.Tuple3<Functional, StaticTypeReplacer, TraitType>> a,
                               edu.rice.cs.plt.tuple.Pair<IdOrOpOrAnonymousName, scala.Tuple3<Functional, StaticTypeReplacer, TraitType>> b) {
                int c = NodeUtil.nameString(a.first()).compareTo(NodeUtil.nameString(b.first()));
                if (c == 0) c = a.second()._1().toString().compareTo(b.second()._1().toString());
                if (c == 0) c = a.second()._3().toString().compareTo(b.second()._3().toString());
                if (c == 0) c = Integer.compare(a.second()._1().getSpan().getBegin().getLine(), b.second()._1().getSpan().getBegin().getLine());
                if (c == 0) c = Integer.compare(a.second()._1().getSpan().getBegin().column(), b.second()._1().getSpan().getBegin().column());
                return c;
            }
        });
        return out;
    }

    private void dumpMethodChaining(String [] superInterfaces, boolean includeCurrent) {
        debug("Dump method chaining");
        /*
         * If the number of supertraits is 0, there is nothing to inherit.
         * If it is one, inheritance comes via the class hierarchy.
         * If not includeCurrent, then there are no own-trait methods to forward.
         *
         * In that case, there is nothing to do.
         */
        if (!includeCurrent && superInterfaces.length <= 1 && payloadObjectSuper == null) return;

        TraitType currentTraitObjectType = STypesUtil.declToTraitType(currentTraitObjectDecl);
        List<TraitTypeWhere> extendsClause = NodeUtil.getExtendsClause(currentTraitObjectDecl);
        Relation<IdOrOpOrAnonymousName, scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>
            alreadyIncluded;
        /*
         * Initialize alreadyIncluded to empty, or to the inherited methods
         * from the first t
         */
        if (payloadObjectSuper != null || extendsClause.size() == 0 || !(extendsClause.get(0).getBaseType() instanceof TraitType)) {
            alreadyIncluded =
                new IndexedRelation<IdOrOpOrAnonymousName,
                             scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>();
        } else {
//          alreadyIncluded = STypesUtil.inheritedMethods(extendsClause.subList(0,1), typeAnalyzer);
            alreadyIncluded = firstSupertraitMethods((TraitType)(extendsClause.get(0).getBaseType()));
	    debug("Already included: ", alreadyIncluded);
        }
        /* The bridges of the classes of the supertraits that this class does not extend, ahead
         * of the forwarders below: a bridge to the declaration that replaces another at the same
         * parameter types takes that declaration's name and descriptor.  A payload object's
         * class extends its payload class, the class of no supertrait, so it writes the
         * bridges of every supertrait's class: alreadyIncluded is empty for it. */
        {
            Set<Functional> viaFirst = Collections.newSetFromMap(new java.util.IdentityHashMap<Functional, Boolean>());
            for (scala.Tuple3<Functional, StaticTypeReplacer, TraitType> f : alreadyIncluded.secondSet())
                viaFirst.add(f._1());
            laterSupertraitBridges(currentTraitObjectType, viaFirst);
            tupleElementsMethods(currentTraitObjectType, viaFirst);
        }
	//        System.err.println("For " + currentTraitObjectType + " the already included methods are " + alreadyIncluded);
        /*
         * Apparently allMethods returns the transitive closure of all methods
         * declared in a particular trait or object and the types it extends.
         * Iterate over all of them, noting the ones with bodies, that are not
         * already defined in this type or the first extending type (those
         * defined in this type are conditional on includeCurrent).
         *
         * Note that extends clauses should be minimal by this point, or at
         * least as-if minimal; we don't want to be dealing with duplicated
         * methods that would not trigger overriding by the meet rule (if the
         * extends clause is minimal, and a method is defined twice in the
         * extends clause, then it needs to be disambiguated in this type).
         */
        /*
         * The methods to consider are those of this trait or object and of the types that it
         * extends, without each declaration that a type below its own replaces at the same
         * parameter types, self apart (Specification/basic/traits.tex, section "Method
         * Declarations").  The rule names one declaration of each such group whatever the
         * order of the gathered methods, so no method is written twice and the declaration
         * of the lowest type runs.
         */
        Relation<IdOrOpOrAnonymousName, scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>
            toConsider = STypesUtil.allMethodsNotReplaced(currentTraitObjectType, typeAnalyzer);
        List<scala.Tuple5<Functional, StaticTypeReplacer, TraitType, Functional, TraitType>> hidden =
            STypesUtil.overriddenNotProvided(currentTraitObjectType, typeAnalyzer);
        Map<Functional, Functional> overriddenHere = overriddenNotProvided(hidden);
        debug("Considering chains for ", currentTraitObjectType, ": ", toConsider);
        for (edu.rice.cs.plt.tuple.Pair<IdOrOpOrAnonymousName,scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>
                 assoc : inWrittenOrder(toConsider)) {
            scala.Tuple3<Functional, StaticTypeReplacer, TraitType> tup = assoc.second();
            TraitType tupTrait = tup._3();
            StaticTypeReplacer inst = tup._2();
            Functional fnl = (tup._1()); // better be true
            //System.err.println("  "+assoc.first()+" "+tupTrait+" "+fnl);
            /* Skip non-definitions. */
            if (!hasBodyInItsTrait(fnl, tupTrait)) {
                // need to worry about tighter definitions in implementing types.
                continue;
            }
            /* Skip a declaration that an override keeps this type from inheriting: a call at
             * its signature runs the override (dumpOverloadedMethodChaining). */
            if (overriddenHere.containsKey(fnl)) continue;

            List<StaticParam> static_parameters = fnl.staticParameters();
            
	    //            if (tupTrait.equals(currentTraitObjectType)) {
            if (typeAnalyzer.equiv(tupTrait, currentTraitObjectType)) {
                /* If defined in the current trait. */
                if (includeCurrent) {
                    // Trait, not object
                    generateForwardingFor(fnl, inst, currentTraitObjectType, tupTrait); // swapped
                    generateForwardingFor(fnl, fnl, true, inst, currentTraitObjectType, tupTrait, false); // swapped
                }
            } else {
                /* If not defined in the current trait. */
		boolean alreadyThere = false;

		/* Iterate over tuples for
		 * already-defined methods
		 * whose names match
		 * that of the method being considered (assoc.first()).
		 *
		 * If the trait of the method being considered,
		 * and the trait of any name-matching already included method
		 * match, then don't generate a wrapper.
		 *
		 * DOES THIS HAVE A BUG IN IT?  WHAT ABOUT OVERLOADED METHODS?
		 * Their names will match, but the parameter types need not.
		 */
		debug("For method ", assoc.first(), ", does any of these match: ", alreadyIncluded.matchFirst(assoc.first()));
		for (scala.Tuple3<Functional, StaticTypeReplacer, TraitType> tupAlready :
			 alreadyIncluded.matchFirst(assoc.first())) {
		    if (tupAlready._3().equals(tupTrait)) {
		        alreadyThere = true;
	            break;
		    }
		    
		    StaticTypeReplacer str = tupAlready._2();
		    Type alreadyType = str.replaceIn(tupAlready._3());
		    if (typeAnalyzer.equiv(alreadyType,tupTrait)) {
			//System.err.println("    " + fnl + " already imported by first supertrait.");
			alreadyThere = true;
			break;
		    }
		}
		if (!alreadyThere) {
		    /* A forwarder to an inherited body, where no method of the class has its
		     * name and descriptor, as the class's own (CodeGenClassWriter). */
		    cw.startBridges();
		    generateForwardingFor(fnl, inst, currentTraitObjectType, tupTrait); // swapped
		    generateForwardingFor(fnl, fnl, true, inst, currentTraitObjectType, tupTrait, false); // swapped
		    cw.endBridges();
		}
	    }
        }
        overrideBridges(currentTraitObjectType, alreadyIncluded, hidden);
    }

    /*
     * Whether the trait that declares the method fnl holds a body for it.  A declaration read
     * from an imported api has no body there; unless it has the modifier abstract its body is
     * in the component that exports the api, as the checker's AbstractMethodChecker reads it.
     * A field's getter or setter has none.
     */
    private boolean hasBodyInItsTrait(Functional fnl, TraitType declaring) {
        if (fnl.body().isSome()) return true;
        if (fnl instanceof FieldGetterOrSetterMethod && ((FieldGetterOrSetterMethod) fnl).fnDecl().isNone())
            return false;
        return declaring.getName().getApiName().isSome() && !fnl.mods().isAbstract();
    }

    /*
     * Each declaration that a declaration with the modifier override keeps a trait or object, or
     * a type above it, from inheriting, and that the type does not provide, mapped to that
     * override, from the list that STypesUtil.overriddenNotProvided gives for the type (the
     * checker's table of what an override keeps from being inherited;
     * Specification/basic/traits.tex, section "Method Declarations").  Where two overrides keep
     * one declaration, it maps to the first by place, as overrideBridges takes it: the list
     * comes in the order of the identity hashes, so that two compiles forwarded an object's
     * inherited m(x: B) to its override m(x: A) in one and to its override m(x: Any) in the
     * other.
     */
    private static Map<Functional, Functional> overriddenNotProvided(
            List<scala.Tuple5<Functional, StaticTypeReplacer, TraitType, Functional, TraitType>> hidden) {
        Map<Functional, Functional> result = new java.util.IdentityHashMap<Functional, Functional>();
        for (scala.Tuple5<Functional, StaticTypeReplacer, TraitType, Functional, TraitType> t : hiddenByPlace(hidden))
            if (!result.containsKey(t._1()))
                result.put(t._1(), t._4());
        return result;
    }

    /* STypesUtil.overriddenNotProvided's list by the places of the declarations kept from being
     * inherited, then by those of the overrides (PLACE_ORDER). */
    private static List<scala.Tuple5<Functional, StaticTypeReplacer, TraitType, Functional, TraitType>> hiddenByPlace(
            List<scala.Tuple5<Functional, StaticTypeReplacer, TraitType, Functional, TraitType>> hidden) {
        List<scala.Tuple5<Functional, StaticTypeReplacer, TraitType, Functional, TraitType>> byPlaceHidden = new ArrayList<scala.Tuple5<Functional, StaticTypeReplacer, TraitType, Functional, TraitType>>(hidden);
        Collections.sort(byPlaceHidden, new Comparator<scala.Tuple5<Functional, StaticTypeReplacer, TraitType, Functional, TraitType>>() {
            public int compare(scala.Tuple5<Functional, StaticTypeReplacer, TraitType, Functional, TraitType> a, scala.Tuple5<Functional, StaticTypeReplacer, TraitType, Functional, TraitType> b) {
                int c = PLACE_ORDER.compare(new scala.Tuple3<Functional, StaticTypeReplacer, TraitType>(a._1(), a._2(), a._3()),
                                            new scala.Tuple3<Functional, StaticTypeReplacer, TraitType>(b._1(), b._2(), b._3()));
                if (c == 0) c = PLACE_ORDER.compare(new scala.Tuple3<Functional, StaticTypeReplacer, TraitType>(a._4(), a._2(), a._5()),
                                                    new scala.Tuple3<Functional, StaticTypeReplacer, TraitType>(b._4(), b._2(), b._5()));
                return c;
            }
        });
        return byPlaceHidden;
    }

    /*
     * Stops where the bridge from the declaration p, at its instance inst, to the declaration
     * o that overrides it cannot be compiled yet: where either has static parameters of its
     * own, as a generic method is compiled to a closure finder; where either has a varargs
     * parameter, one JVM parameter that holds the array of its arguments, and the other not
     * the same (sameVarargs), since the bridge hands each JVM parameter on as it is; or where
     * the current trait or object has static parameters and the parameter types of p or o
     * name a static parameter, since at an instance that makes the two parameter types equal
     * the class would hold the bridge and the override under one signature.
     */
    private void checkOverrideCompilable(Functional p, StaticTypeReplacer inst, Functional o,
                                         OverloadingOracle oa) {
        if (!p.staticParameters().isEmpty() || !o.staticParameters().isEmpty())
            throw sayWhat(o.name(), "Can't compile an override of or by a method with static parameters of its own yet.");
        if (!sameVarargs(p, inst, o))
            throw sayWhat(o.name(), "Can't compile an override of or by a varargs method yet, " +
                          "where the two do not have the same varargs parameter.");
        if (!currentTraitObjectDecl.getHeader().getStaticParams().isEmpty() &&
            (mentionsTypeVariable(inst.replaceInEverything(oa.getNoSelfDomainType(p))) ||
             mentionsTypeVariable(oa.getNoSelfDomainType(o))))
            throw sayWhat(o.name(), "Can't compile an override in a trait or object with static parameters, " +
                          "where its parameter types or the overridden declaration's name a static parameter, yet.");
    }

    /*
     * Neither p, at its instance inst, nor o has a varargs parameter, or both have as many
     * parameters and their varargs parameters one type.
     */
    private boolean sameVarargs(Functional p, StaticTypeReplacer inst, Functional o) {
        List<Param> ps = p.parameters();
        List<Param> os = o.parameters();
        boolean pv = !ps.isEmpty() && NodeUtil.isVarargsParam(ps.get(ps.size() - 1));
        boolean ov = !os.isEmpty() && NodeUtil.isVarargsParam(os.get(os.size() - 1));
        if (!pv && !ov) return true;
        return pv && ov && ps.size() == os.size() &&
            typeAnalyzer.equiv(inst.replaceIn(ps.get(ps.size() - 1).getVarargsType().unwrap()),
                               os.get(os.size() - 1).getVarargsType().unwrap());
    }

    /*
     * The declarations of the component's overloaded names whose instances a closure table
     * caches, a generic one or a functional method of a generic trait, in the order in which
     * the component class declares the tables and its static initializer makes them: by name,
     * then by the declaration's line and column.  topLevelOverloads holds each name's
     * declarations in sets that iterate in the order of the Functionals' identity hashes, so
     * that two compiles of one source wrote the fields in two orders (R-996).  The sort is
     * stable, and reads no identity hash and no absolute path.
     */
    private static List<Functional> tabledInWrittenOrder(Map<IdOrOpOrAnonymousName, MultiMap<Integer, Functional>> overloads) {
        final List<edu.rice.cs.plt.tuple.Pair<String, Functional>> out =
            new ArrayList<edu.rice.cs.plt.tuple.Pair<String, Functional>>();
        for (Map.Entry<IdOrOpOrAnonymousName, MultiMap<Integer, Functional>> e : overloads.entrySet())
            for (Set<Functional> paramDefns : e.getValue().values())
                for (Functional def : paramDefns)
                    if (def.staticParameters().size() > 0 ||                              //if method generic
                            ( def instanceof FunctionalMethod &&                          //or if it is a functional method
                              ((FunctionalMethod) def).traitStaticParameters().size() > 0 //and the defining trait is generic
                            ))                                                            //then need a cache for instantiations
                        out.add(new edu.rice.cs.plt.tuple.Pair<String, Functional>(NodeUtil.nameString(e.getKey()), def));
        Collections.sort(out, new Comparator<edu.rice.cs.plt.tuple.Pair<String, Functional>>() {
            public int compare(edu.rice.cs.plt.tuple.Pair<String, Functional> a,
                               edu.rice.cs.plt.tuple.Pair<String, Functional> b) {
                int c = a.first().compareTo(b.first());
                if (c == 0) c = Integer.compare(a.second().getSpan().getBegin().getLine(), b.second().getSpan().getBegin().getLine());
                if (c == 0) c = Integer.compare(a.second().getSpan().getBegin().column(), b.second().getSpan().getBegin().column());
                return c;
            }
        });
        List<Functional> defs = new ArrayList<Functional>(out.size());
        for (edu.rice.cs.plt.tuple.Pair<String, Functional> p : out) defs.add(p.second());
        return defs;
    }

    /*
     * The declarations of a bridge's candidates in the order of their places, file then line
     * then column, and then of the types that provide them, as the checker takes a tie's
     * candidates: so that where two candidates tie, the bridge that a compile writes follows
     * the source, and no identity hash of the JVM, which orders the set that holds them.
     */
    private static List<scala.Tuple3<Functional, StaticTypeReplacer, TraitType>> byPlace(Iterable<scala.Tuple3<Functional, StaticTypeReplacer, TraitType>> decls) {
        List<scala.Tuple3<Functional, StaticTypeReplacer, TraitType>> out = new ArrayList<scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>();
        for (scala.Tuple3<Functional, StaticTypeReplacer, TraitType> d : decls) out.add(d);
        Collections.sort(out, PLACE_ORDER);
        return out;
    }

    private static final Comparator<scala.Tuple3<Functional, StaticTypeReplacer, TraitType>> PLACE_ORDER = new Comparator<scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>() {
        public int compare(scala.Tuple3<Functional, StaticTypeReplacer, TraitType> a, scala.Tuple3<Functional, StaticTypeReplacer, TraitType> b) {
            Span sa = a._1().getSpan();
            Span sb = b._1().getSpan();
            int c = sa.getFileName().compareTo(sb.getFileName());
            if (c == 0) c = Integer.compare(sa.getBegin().getLine(), sb.getBegin().getLine());
            if (c == 0) c = Integer.compare(sa.getBegin().column(), sb.getBegin().column());
            if (c == 0) c = a._3().toString().compareTo(b._3().toString());
            return c;
        }
    };

    /*
     * For each declaration that an override of a type above the trait or object tt keeps tt
     * from inheriting, where tt's class does not inherit the bridge of the class of the type
     * that declares the override, as it does through its first supertrait: a method at the
     * declaration's signature that forwards to the override, as that class has one
     * (dumpOverloadedMethodChaining).  first holds the methods that tt's first supertrait
     * gives its class, and hidden the list of STypesUtil.overriddenNotProvided for tt.  One
     * bridge for each overridden declaration.  The bridge names the declaration at its
     * instance in tt and the override at the override's own instance in tt, as the forwarder
     * that tt's class writes for the override's body names it (dumpMethodChaining).
     */
    private void overrideBridges(TraitType tt,
            Relation<IdOrOpOrAnonymousName, scala.Tuple3<Functional, StaticTypeReplacer, TraitType>> first,
            List<scala.Tuple5<Functional, StaticTypeReplacer, TraitType, Functional, TraitType>> hidden) {
        Set<Functional> viaFirst = Collections.newSetFromMap(new java.util.IdentityHashMap<Functional, Boolean>());
        for (scala.Tuple3<Functional, StaticTypeReplacer, TraitType> f : first.secondSet())
            viaFirst.add(f._1());
        Set<Functional> bridged = Collections.newSetFromMap(new java.util.IdentityHashMap<Functional, Boolean>());
        Map<Functional, StaticTypeReplacer> instances = null;
        /* Each bridge where no method of the class has its name and descriptor (CodeGenClassWriter). */
        /* Where two overrides keep one declaration from tt, the bridge goes to the first by place. */
        List<scala.Tuple5<Functional, StaticTypeReplacer, TraitType, Functional, TraitType>> byPlaceHidden = hiddenByPlace(hidden);
        cw.startBridges();
        for (scala.Tuple5<Functional, StaticTypeReplacer, TraitType, Functional, TraitType> t : byPlaceHidden) {
            if (typeAnalyzer.equiv(t._5(), tt) || viaFirst.contains(t._4()) || !bridged.add(t._1()))
                continue;
            checkOverrideCompilable(t._1(), t._2(), t._4(), new OverloadingOracle(typeAnalyzer));
            if (instances == null) {
                instances = new java.util.IdentityHashMap<Functional, StaticTypeReplacer>();
                for (scala.Tuple3<Functional, StaticTypeReplacer, TraitType> m : byPlace(STypesUtil.allMethods(tt, typeAnalyzer).secondSet()))
                    if (!instances.containsKey(m._1())) instances.put(m._1(), m._2());
            }
            StaticTypeReplacer overrideInstance = instances.get(t._4());
            generateForwardingFor(t._1(), t._4(), false, t._2(),
                                  overrideInstance != null ? overrideInstance : t._2(), tt, tt, true);
        }
        cw.endBridges();
    }

    /*
     * The bridges that the class of a supertrait of the trait or object tt holds and that tt's
     * class does not inherit, since a class extends the class of its first supertrait only
     * (forTraitDecl), and forwards the declared methods of the others (dumpMethodChaining).  For
     * each dotted method d that tt inherits: where the declarations of tt and its supertraits
     * below d's trait that have d's name and, at tt's instance, d's parameter types, have one of
     * the lowest type, m, and m is not reached through the first supertrait, the bridge from d to
     * m that dumpOverloadedMethodChaining writes in the class of m's type.  Where m is tt's own,
     * that pass has written the bridge from each declaration that tt inherits as its supertraits
     * provide them, but not from one that a declaration of a type between replaces, as Indexed's
     * map replaces Generator's for ReadableArray, whose class does not extend Indexed's.  Three
     * kinds: the generic narrowing finder, where d and m have static parameters of their own and
     * m's finder has another name; the bridge that joins a tuple's elements, where d takes at
     * tt's instance as one value the tuple whose elements m takes (joinsTupleElements); and the
     * plain narrowing bridge, where m narrows d's return type (narrowsReturnType), as Array1's
     * opr[_:TrivialOpenRange] narrows Indexed's and ReadableArray's.  viaFirst
     * holds the declarations of the first supertrait and of the types above it, whose classes'
     * bridges tt's class inherits.  Each bridge where no method of the class has its name and
     * descriptor (CodeGenClassWriter).
     */
    private void laterSupertraitBridges(TraitType tt, Set<Functional> viaFirst) {
        MultiMap<IdOrOpOrAnonymousName, scala.Tuple3<Functional, StaticTypeReplacer, TraitType>> byName =
            new MultiMap<IdOrOpOrAnonymousName, scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>();
        for (edu.rice.cs.plt.tuple.Pair<IdOrOpOrAnonymousName,scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>
                 assoc : STypesUtil.allMethods(tt, typeAnalyzer)) {
            scala.Tuple3<Functional, StaticTypeReplacer, TraitType> t = assoc.second();
            Functional f = t._1();
            if (f instanceof ParametricOperator || !(f instanceof HasSelfType) ||
                ((HasSelfType) f).selfPosition() != Naming.NO_SELF)
                continue;
            byName.putItem(t._2().replaceIn(assoc.first()), t);
        }
        cw.startBridges();
        for (Set<scala.Tuple3<Functional, StaticTypeReplacer, TraitType>> declSet : byName.values()) {
            List<scala.Tuple3<Functional, StaticTypeReplacer, TraitType>> decls = byPlace(declSet);
            for (scala.Tuple3<Functional, StaticTypeReplacer, TraitType> d : decls) {
                Functional df = d._1();
                boolean generic = !df.staticParameters().isEmpty();
                String dTypes = parameterTypesAtInstance(df, d._2());
                List<scala.Tuple3<Functional, StaticTypeReplacer, TraitType>> below =
                    new ArrayList<scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>();
                for (scala.Tuple3<Functional, StaticTypeReplacer, TraitType> m : decls) {
                    Functional mf = m._1();
                    if (mf == df || mf.staticParameters().size() != df.staticParameters().size() ||
                        !typeAnalyzer.lteq(m._3(), d._3()) || typeAnalyzer.lteq(d._3(), m._3()) ||
                        !dTypes.equals(parameterTypesAtInstance(mf, m._2())))
                        continue;
                    below.add(m);
                }
                scala.Tuple3<Functional, StaticTypeReplacer, TraitType> lowest = null;
                for (scala.Tuple3<Functional, StaticTypeReplacer, TraitType> m : below) {
                    boolean lowestHere = true;
                    for (scala.Tuple3<Functional, StaticTypeReplacer, TraitType> o : below)
                        if (!typeAnalyzer.lteq(m._3(), o._3())) { lowestHere = false; break; }
                    if (lowestHere) { lowest = m; break; }
                }
                if (lowest == null || viaFirst.contains(lowest._1()))
                    continue;
                Functional mf = lowest._1();
                if (generic) {
                    if (!genericMethodName(df, Naming.NO_SELF).equals(genericMethodName(mf, Naming.NO_SELF)))
                        genericNarrowingFinder(tt, df, mf);
                } else if (joinsTupleElements(df, d._2(), mf) ||
                           narrowsReturnType(df, d._2(), mf, lowest._2()))
                    generateForwardingFor(df, mf, false, d._2(),
                                          typeAnalyzer.equiv(lowest._3(), tt) ? null : lowest._2(), tt, tt, true);
            }
        }
        cw.endBridges();
    }

    /*
     * Whether the dotted method func, at the instance inst, narrows the return type of the
     * dotted method super_func, at super_inst, at the same parameter types: neither has static
     * parameters of its own, and each answers a trait type, func's a strict subtype of
     * super_func's, of another name, so that their methods' descriptors differ at every
     * instance.  So ReadableArray's opr[_:TrivialOpenRange]: ReadableArray[\E,I\] narrows
     * Indexed's, which answers Indexed[\E,I\].
     */
    private boolean narrowsReturnType(Functional super_func, StaticTypeReplacer super_inst,
                                      Functional func, StaticTypeReplacer inst) {
        if (!super_func.staticParameters().isEmpty() || !func.staticParameters().isEmpty() ||
            super_func.getReturnType().isNone() || func.getReturnType().isNone())
            return false;
        Type from = super_inst.replaceIn(super_func.getReturnType().unwrap());
        Type to = inst.replaceIn(func.getReturnType().unwrap());
        return from instanceof TraitType && to instanceof TraitType &&
            !((TraitType) from).getName().getText().equals(((TraitType) to).getName().getText()) &&
            typeAnalyzer.lteq(to, from) && !typeAnalyzer.lteq(from, to);
    }

    /*
     * The methods at a tuple's elements of the trait or object tt (F-378's convention).  For
     * each dotted method d without static parameters of its own that tt has, whose one
     * parameter's declared type is no tuple type and which tt's instance makes a tuple, so that
     * d's method takes the tuple as one value: where no declaration of d's name that tt has
     * takes the tuple's elements, a method of d's name at the elements that makes the tuple
     * and calls d's method on self.  The class loader writes such a method beside each method
     * of a class that it instantiates at a tuple (Instantiater.visitMethod), but neither in an
     * interface nor in a class whose own extends clause fixes a supertrait's type parameter at
     * a tuple, as Array2 fixes ReadableArray's index at a pair; a call of the subscript a[i, j]
     * and a dispatch method's arm for a pair name the method at the elements.  With viaFirst
     * null, tt's interface declares each such method; otherwise tt's class writes its body,
     * except for a d reached through the first supertrait, whose class gives it.  Each where
     * no method of the class has its name and descriptor (CodeGenClassWriter).
     */
    private void tupleElementsMethods(TraitType tt, Set<Functional> viaFirst) {
        MultiMap<IdOrOpOrAnonymousName, scala.Tuple3<Functional, StaticTypeReplacer, TraitType>> byName =
            new MultiMap<IdOrOpOrAnonymousName, scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>();
        for (edu.rice.cs.plt.tuple.Pair<IdOrOpOrAnonymousName,scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>
                 assoc : STypesUtil.allMethods(tt, typeAnalyzer)) {
            scala.Tuple3<Functional, StaticTypeReplacer, TraitType> t = assoc.second();
            Functional f = t._1();
            if (!f.staticParameters().isEmpty() || f instanceof ParametricOperator ||
                !(f instanceof HasSelfType) || ((HasSelfType) f).selfPosition() != Naming.NO_SELF)
                continue;
            byName.putItem(t._2().replaceIn(assoc.first()), t);
        }
        String receiverClass = NamingCzar.jvmTypeDesc(tt, component.getName(), Flatten.Role.INTERFACE);
        int op = springBoardClass == null ? INVOKEVIRTUAL : INVOKEINTERFACE;
        Set<String> written = new HashSet<String>();
        cw.startBridges();
        for (Set<scala.Tuple3<Functional, StaticTypeReplacer, TraitType>> declSet : byName.values()) {
            List<scala.Tuple3<Functional, StaticTypeReplacer, TraitType>> decls = byPlace(declSet);
            for (scala.Tuple3<Functional, StaticTypeReplacer, TraitType> d : decls) {
                Functional df = d._1();
                if (df.parameters().size() != 1 || (viaFirst != null && viaFirst.contains(df))) continue;
                Span span = NodeUtil.getSpan(df.name());
                Type declared = NodeUtil.getParamType(df.parameters(), span);
                Type boxed = paramTypeAtInstance(declared, d._2());
                if (declared instanceof TupleType || !takesTupleBoxed(boxed)) continue;
                TupleType tuple = (TupleType) ((TupleType) boxed).getElements().get(0);
                String elements = NamingCzar.jvmTypeDesc(tuple, thisApi(), Flatten.Role.PARAMETERS);
                boolean taken = false;
                for (scala.Tuple3<Functional, StaticTypeReplacer, TraitType> m : decls) {
                    Type at = paramTypeAtInstance(NodeUtil.getParamType(m._1().parameters(), span), m._2());
                    if (m != d && !takesTupleBoxed(at) && at instanceof TupleType &&
                        elements.equals(NamingCzar.jvmTypeDesc(at, thisApi(), Flatten.Role.PARAMETERS))) {
                        taken = true;
                        break;
                    }
                }
                if (taken) continue;
                String rangeDesc = NamingCzar.jvmTypeDesc(d._2().replaceIn(df.getReturnType().unwrap()),
                                                          component.getName(), Flatten.Role.RESULT);
                String boxedSig = NamingCzar.jvmSignatureFor(boxed, rangeDesc, -1, tt, component.getName());
                String elementsSig = Flatten.spreadParameter(boxedSig);
                String mname = singleName(df.name());
                if (!written.add(mname + elementsSig)) continue;
                if (viaFirst == null) {
                    abstractMethod(elementsSig, mname);
                    continue;
                }
                tupleMakingBridge(mname, elementsSig, tuple, receiverClass, mname, op, boxedSig);
            }
        }
        cw.endBridges();
    }

    /*
     * The parameter types of the dotted method f at the instance inst, as a type descriptor in
     * which f's own static parameters are named by their places, so that two declarations of
     * one method compare equal whatever they name their static parameters, followed by the
     * bounds of those static parameters, Any left out, so that two declarations whose static
     * parameters have other bounds, which overload each other (P-45), compare unequal.  The
     * kinds of the static parameters need no place in it: the checker refuses a declaration
     * that replaces another with a static parameter of another kind
     * (OverloadingOracle.satisfiesPositionalRule).
     */
    private String parameterTypesAtInstance(Functional f, StaticTypeReplacer inst) {
        Span span = NodeUtil.getSpan(f.name());
        Type t = NodeUtil.getParamType(f.parameters(), span);
        List<StaticParam> sps = f.staticParameters();
        StringBuilder bounds = new StringBuilder();
        if (!sps.isEmpty()) {
            List<StaticArg> places = new ArrayList<StaticArg>();
            for (int i = 0; i < sps.size(); i++) {
                StaticParam sp = sps.get(i);
                String place = Naming.UP_INDEX + "place" + i;
                places.add(sp.getName() instanceof Op
                           ? NodeFactory.makeOpArg(span, NodeFactory.makeOp(span, place))
                           : STypesUtil.staticParamToArg(NodeFactory.makeStaticParam(sp,
                                 NodeFactory.makeId(span, place), sp.getExtendsClause())));
            }
            StaticTypeReplacer byPlace = new StaticTypeReplacer(sps, places);
            t = byPlace.replaceIn(t);
            for (int i = 0; i < sps.size(); i++) {
                bounds.append(';').append(i).append(':');
                for (BaseType b : sps.get(i).getExtendsClause())
                    if (!(b instanceof com.sun.fortress.nodes.AnyType))
                        bounds.append(NamingCzar.jvmTypeDesc(inst.replaceIn(byPlace.replaceIn(b)), thisApi(), Flatten.Role.CLASS)).append(',');
            }
        }
        return NamingCzar.jvmTypeDesc(inst.replaceIn(t), thisApi(), Flatten.Role.PARAMETERS) + bounds;
    }

    /*
     * In the class of the trait or object tt, the finder of the generic method super_func, which
     * forwards to the finder of narrowed_func, whose schema narrows super_func's at the same
     * parameter types: a call at super_func's schema finds narrowed_func's closure.
     */
    private void genericNarrowingFinder(TraitType tt, Functional super_func, Functional narrowed_func) {
        int selfIndex = ((HasSelfType)super_func).selfPosition();
        String from_name = genericMethodName(super_func, selfIndex);
        String to_name = genericMethodName(narrowed_func, selfIndex);
        String receiverClass = NamingCzar.jvmTypeDesc(tt, component.getName(), Flatten.Role.INTERFACE);
        MethodVisitor mv = cw.visitMethod(ACC_PUBLIC, from_name, genericMethodClosureFinderSig, null, null);
        mv.visitCode();
        mv.visitVarInsn(ALOAD, 0);
        mv.visitVarInsn(LLOAD, 1);
        mv.visitVarInsn(ALOAD, 3);
        mv.visitMethodInsn(inATrait ? INVOKEINTERFACE : INVOKEVIRTUAL, receiverClass, to_name, genericMethodClosureFinderSig);
        mv.visitInsn(ARETURN);
        mv.visitMaxs(1,1);
        mv.visitEnd();
    }

    /*
     * For the object tt, a bridge at the descriptor of each dotted method or getter that it
     * inherits whose return type a declaration of the same name and parameter types that tt
     * has, its own or inherited, narrows: the bridge forwards to the narrowest such
     * declaration, as for a narrowing by a declaration of tt's own of a declaration that
     * dumpOverloadedMethodChaining considers.  A call at the inherited declaration's
     * descriptor, through the interface of a type above, then finds a method also where
     * neither the object's own declarations nor its superclass give one: where another
     * inherited declaration covers the narrowed one at the same parameter types, as
     * RangeWithLeft's left(): Just covers Range's left(): Maybe, or where the narrowing
     * declaration is inherited from a supertrait other than the first.  Left out: a
     * declaration with static parameters of its own, a functional method, and a pair whose
     * types name a static parameter, which one instance could give a single descriptor.
     */
    private void narrowingBridges(TraitType tt) {
        OverloadingOracle oa = new OverloadingOracle(typeAnalyzer);
        MultiMap<IdOrOpOrAnonymousName, scala.Tuple3<Functional, StaticTypeReplacer, TraitType>> byName =
            new MultiMap<IdOrOpOrAnonymousName, scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>();
        for (edu.rice.cs.plt.tuple.Pair<IdOrOpOrAnonymousName,scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>
                 assoc : STypesUtil.allMethods(tt, typeAnalyzer)) {
            scala.Tuple3<Functional, StaticTypeReplacer, TraitType> t = assoc.second();
            Functional f = t._1();
            if (!f.staticParameters().isEmpty() || f instanceof ParametricOperator ||
                !(f instanceof HasSelfType) || ((HasSelfType) f).selfPosition() != Naming.NO_SELF)
                continue;
            byName.putItem(t._2().replaceIn(assoc.first()), t);
        }
        cw.startBridges();
        for (Set<scala.Tuple3<Functional, StaticTypeReplacer, TraitType>> declSet : byName.values()) {
            List<scala.Tuple3<Functional, StaticTypeReplacer, TraitType>> decls = byPlace(declSet);
            for (scala.Tuple3<Functional, StaticTypeReplacer, TraitType> d : decls) {
                Type dDomain = d._2().replaceInEverything(oa.getNoSelfDomainType(d._1()));
                Type dRange = d._2().replaceInEverything(oa.getRangeType(d._1()));
                scala.Tuple3<Functional, StaticTypeReplacer, TraitType> narrowest = null;
                Type narrowestRange = null;
                for (scala.Tuple3<Functional, StaticTypeReplacer, TraitType> m : decls) {
                    if (m == d) continue;
                    Type mDomain = m._2().replaceInEverything(oa.getNoSelfDomainType(m._1()));
                    if (!oa.lteq(dDomain, mDomain) || !oa.lteq(mDomain, dDomain)) continue;
                    Type mRange = m._2().replaceInEverything(oa.getRangeType(m._1()));
                    if (!oa.lteq(mRange, dRange) || oa.lteq(dRange, mRange)) continue;
                    if (narrowest == null ||
                        (oa.lteq(mRange, narrowestRange) && !oa.lteq(narrowestRange, mRange))) {
                        narrowest = m;
                        narrowestRange = mRange;
                    }
                }
                if (narrowest == null || mentionsTypeVariable(dDomain) || mentionsTypeVariable(dRange) ||
                    mentionsTypeVariable(narrowestRange))
                    continue;
                generateForwardingFor(d._1(), narrowest._1(), false, d._2(), narrowest._2(), tt, tt, true);
            }
        }
        cw.endBridges();
    }

    /*
     * The methods of the first supertrait, as STypesUtil.allMethods gives them, except that the
     * trait of each declaration that the supertrait itself makes is named as the extends clause
     * names it.  allMethods names that trait as the trait's own declaration does, and the
     * declaration of a trait of an imported api names it without the api; the trait table, made
     * over this component, does not find that name.  A declaration of a supertrait of the first
     * one keeps the name that allMethods gives it, the name of an extends clause.
     */
    private Relation<IdOrOpOrAnonymousName, scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>
        firstSupertraitMethods(TraitType first) {
        Relation<IdOrOpOrAnonymousName, scala.Tuple3<Functional, StaticTypeReplacer, TraitType>> methods =
            STypesUtil.allMethods(first, typeAnalyzer);
        Option<TypeConsIndex> index = typeAnalyzer.traits().typeCons(first.getName());
        if (index.isNone() || !(index.unwrap() instanceof TraitIndex)) return methods;
        TraitIndex ti = (TraitIndex) index.unwrap();
        Set<Functional> own = Collections.newSetFromMap(new java.util.IdentityHashMap<Functional, Boolean>());
        own.addAll(ti.dottedMethods().secondSet());
        own.addAll(ti.functionalMethods().secondSet());
        own.addAll(ti.getters().values());
        own.addAll(ti.setters().values());
        Relation<IdOrOpOrAnonymousName, scala.Tuple3<Functional, StaticTypeReplacer, TraitType>> result =
            new IndexedRelation<IdOrOpOrAnonymousName, scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>(false);
        for (edu.rice.cs.plt.tuple.Pair<IdOrOpOrAnonymousName, scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>
                 assoc : methods) {
            scala.Tuple3<Functional, StaticTypeReplacer, TraitType> tup = assoc.second();
            if (own.contains(tup._1())) {
                TraitType declared = tup._3();
                TraitType named = NodeFactory.makeTraitType(NodeUtil.getSpan(declared), NodeUtil.isParenthesized(declared),
                                                            first.getName(), declared.getArgs(),
                                                            declared.getTraitStaticParams());
                tup = new scala.Tuple3<Functional, StaticTypeReplacer, TraitType>(tup._1(), tup._2(), named);
            }
            result.add(assoc.first(), tup);
        }
        return result;
    }

    /*
     * The names that the current trait or object inherits two declarations of, one whose
     * domain lies strictly below the other's, where the two do not both come through its
     * first supertrait.  Its class extends the class of its first supertrait only
     * (forTraitDecl), so the dispatch method that the class of a later supertrait holds for
     * that supertrait's own more specific declaration (this method, run for that supertrait)
     * is not inherited.  Without one of its own, the class runs the wider declaration's body
     * where a call reaches it at the wider declaration's descriptor: a call through the wider
     * trait's type, from a component whose own dispatch does not hold the narrower
     * declaration, as Range's = for a CompactFullRange2D, whose first supertrait is
     * CompactFullRange and whose Range2D comes through FullRange2D.  A payload object's class
     * extends no supertrait's class, so no declaration comes through its first.  A domain that
     * names the current type's own static parameters, as R2[\I\] at the instance that a
     * generic object's extends clause gives its supertraits, is compared with those parameters
     * in its scope, as dumpOverloadedMethodChaining compares a generic type's own declarations.
     * Left out, as by narrowingBridges: a name with a declaration that has static parameters of
     * its own or is a parametric operator, and one whose domain names a static parameter other
     * than the current type's.  inherited is properlyInheritedMethodsNotIdenticallyCovered by
     * name.
     */
    private Set<IdOrOpOrAnonymousName> laterSupertraitOverloadNames(
            List<TraitTypeWhere> extendsClause,
            MultiMap<IdOrOpOrAnonymousName, scala.Tuple3<Functional, StaticTypeReplacer, TraitType>> inherited,
            OverloadingOracle oa) {
        Set<Functional> viaFirst = Collections.newSetFromMap(new java.util.IdentityHashMap<Functional, Boolean>());
        if (payloadObjectSuper == null && extendsClause.size() > 0 &&
            extendsClause.get(0).getBaseType() instanceof TraitType)
            for (scala.Tuple3<Functional, StaticTypeReplacer, TraitType> f :
                     firstSupertraitMethods((TraitType) extendsClause.get(0).getBaseType()).secondSet())
                viaFirst.add(f._1());
        List<StaticParam> ownParams = currentTraitObjectDecl.getHeader().getStaticParams();
        Set<IdOrOpOrAnonymousName> names = new HashSet<IdOrOpOrAnonymousName>();
        for (Map.Entry<IdOrOpOrAnonymousName, Set<scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>> e :
                 inherited.entrySet()) {
            List<scala.Tuple3<Functional, StaticTypeReplacer, TraitType>> decls = byPlace(e.getValue());
            List<Type> domains = new ArrayList<Type>();
            boolean plain = true;
            for (scala.Tuple3<Functional, StaticTypeReplacer, TraitType> d : decls) {
                Functional f = d._1();
                if (!f.staticParameters().isEmpty() || f instanceof ParametricOperator || !(f instanceof HasSelfType)) {
                    plain = false;
                    break;
                }
                Type domain = d._2().replaceInEverything(oa.getNoSelfDomainType(f));
                if (mentionsTypeVariableOtherThan(domain, ownParams)) {
                    plain = false;
                    break;
                }
                domains.add(ownParams.isEmpty() ? domain :
                            STypesUtil.insertStaticParams(STypesUtil.clearStaticParams(domain), ownParams));
            }
            if (!plain) continue;
            search:
            for (int i = 0; i < decls.size(); i++)
                for (int j = 0; j < decls.size(); j++) {
                    Functional narrow = decls.get(i)._1();
                    Functional wide = decls.get(j)._1();
                    if (i == j || narrow == wide ||
                        ((HasSelfType) narrow).selfPosition() != ((HasSelfType) wide).selfPosition() ||
                        (viaFirst.contains(narrow) && viaFirst.contains(wide)))
                        continue;
                    if (oa.lteq(domains.get(i), domains.get(j)) && !oa.lteq(domains.get(j), domains.get(i))) {
                        names.add(e.getKey());
                        break search;
                    }
                }
        }
        return names;
    }

    /**
     * 
     * Deals with overloading and narrowed signatures in the mapping
     * from Fortress methods to Java methods.
     * 
     * The problem comes, e.g., if
     * trait T 
     *   m(T):T
     * end
     * 
     * object O extends T
     *   m(T):O
     * end
     * 
     * In the translation to Java, O's m has a different return type from T's m,
     * thus it has a different signature, thus it does not properly override it
     * in the generated bytecodes.  This has to be detected, and a forwarding 
     * method for O.(T):T has to be created so that calls to T.m(T):T will
     * arrive at O.(T):O.
     * 
     * There are variants of this problem created when T defines a non-abstract
     * m(T), and O defines m(O) -- in that case, there needs to be O.m(x:T) that
     * performs the overloading.
     * 
     *   if (x instanceof O)
     *   then O.m((O)x)
     *   else T.m(x)
     *   Note that because the overloading is only valid in the case
     *   that T defined a method with a body, T.m(x) is expressed as
     *   T$defaultTraitMethods(self, x).
     * 
     * 
     * @param superInterfaces
     * @param includeCurrent
     * @return 
     */
    
    private Map<IdOrOpOrAnonymousName, MultiMap<Integer, Functional>> dumpOverloadedMethodChaining(String [] superInterfaces, boolean includeCurrent) {
        Map<IdOrOpOrAnonymousName, MultiMap<Integer,Functional>> overloadedMethods =
            new HashMap<IdOrOpOrAnonymousName, MultiMap<Integer, Functional>>();

        /*
         * If the number of supertraits is 0, there is nothing to override.
         */
        if (superInterfaces.length < 1)
            return overloadedMethods;
        
        TraitType currentTraitObjectType = STypesUtil.declToTraitTypeEnhanced(currentTraitObjectDecl);
        // TraitType currentTraitObjectType = STypesUtil.declToTraitType(currentTraitObjectDecl);
        List<TraitTypeWhere> extendsClause = NodeUtil.getExtendsClause(currentTraitObjectDecl);
        
        OverloadingOracle oa = new MemberOracle(typeAnalyzer);
        
        /*
         * properlyInheritedMethods is supposed to return methods that are
         * (potentially) inherited by this trait.  The declaration from the
         * most specific trait declaring a given method signature should be
         * what is returned; HOWEVER, there is a bug, in that return types
         * are apparently ignored, so two methods with same domain but different
         * return types will only result in a single method.  This can cause
         * a problem in the case that a method is available from parent and
         * from great-grandparent, AND if the parent-inheritance is not first
         * position (otherwise, a default implementation appears from the
         * parent, though this might not be the correct one).
         * 
         * Note that extends clauses should be minimal by this point, or at
         * least as-if minimal; we don't want to be dealing with duplicated
         * methods that would not trigger overriding by the meet rule (if the
         * extends clause is minimal, and a method is defined twice in the
         * extends clause, then it needs to be disambiguated in this type).
         */
        if (DEBUG_OVERLOADED_METHOD_CHAINING)
            System.err.println("Considering overloads for "+currentTraitObjectType +
                    ", extended=" + Useful.listTranslatedInDelimiters("[", extendsClause, "]", ",", TTWtoString));
            
        Relation<IdOrOpOrAnonymousName, scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>
            toConsider = STypesUtil.properlyInheritedMethodsNotIdenticallyCovered(currentTraitObjectType.getName(), typeAnalyzer);
        Map<Functional, Functional> overriddenHere = overriddenNotProvided(
            STypesUtil.overriddenNotProvided(STypesUtil.declToTraitType(currentTraitObjectDecl), typeAnalyzer));
        
        MultiMap<IdOrOpOrAnonymousName, scala.Tuple3<Functional, StaticTypeReplacer, TraitType>> toConsiderFixed =
            new MultiMap<IdOrOpOrAnonymousName, scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>();
        
        for (edu.rice.cs.plt.tuple.Pair<IdOrOpOrAnonymousName,scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>
        assoc : toConsider) {
            IdOrOpOrAnonymousName n = assoc.first();
            scala.Tuple3<Functional, StaticTypeReplacer, TraitType> tup = assoc.second();
            
            Functional fnl = tup._1();
            StaticTypeReplacer inst = tup._2();
            TraitType tupTrait = tup._3();
            
            IdOrOpOrAnonymousName nn = inst.replaceIn(n);
            
            toConsiderFixed.putItem(nn, tup);
            
        }
        
        
        if (DEBUG_OVERLOADED_METHOD_CHAINING) {
            System.err.println("properlyInheritedMethods  (orig)=" + toConsider);
            System.err.println("properlyInheritedMethods (fixed)=" + toConsiderFixed);
        }
        
        TraitIndex ti = (TraitIndex) typeAnalyzer.traits().typeCons(currentTraitObjectType.getName()).unwrap();
        
        // This is used to fix the type annotation in type_info; it lacks
        // constraints on static parameters.
        StaticTypeReplacer local_inst =
            new StaticTypeReplacer(ti.staticParameters(),
                    STypesUtil.staticParamsToArgsEnhanced(ti.staticParameters()));
        
        MultiMap<IdOrOpOrAnonymousName, Functional> nameToFSets =
            new MultiMap<IdOrOpOrAnonymousName, Functional>();
        
        // Sort defined methods into map from single names to sets of defs
        for (Map.Entry<Id, FieldGetterMethod> ent: ti.getters().entrySet()) {
            nameToFSets.putItem(ent.getKey(), ent.getValue());
        }
        for (Map.Entry<Id, FieldSetterMethod> ent: ti.setters().entrySet()) {
            nameToFSets.putItem(ent.getKey(), ent.getValue());
        }
        /*
         *  There's a glitch here, with the names of functional methods,
         *  vs their names as implemented methods.  Static analyzer works with
         *  names-as-written; code generation wishes to mangle them.
         */
        for (edu.rice.cs.plt.tuple.Pair<IdOrOpOrAnonymousName, FunctionalMethod> ent : ti.functionalMethods()) {
            nameToFSets.putItem(ent.first(), ent.second());
        }
        for (edu.rice.cs.plt.tuple.Pair<IdOrOpOrAnonymousName, DeclaredMethod> ent : ti.dottedMethods()) {
            nameToFSets.putItem(ent.first(), ent.second());
        }
        /* A name that this type does not declare, but among whose inherited declarations its
         * class must dispatch (laterSupertraitOverloadNames): with no declaration of its own,
         * the loop below gathers the inherited ones and writes the dispatch among them. */
        for (IdOrOpOrAnonymousName name : laterSupertraitOverloadNames(extendsClause, toConsiderFixed, oa))
            if (!nameToFSets.containsKey(name)) nameToFSets.putKey(name);
        
        /*
         * The subtype-defined methods can overlap in several ways.
         * Classified by D->R (Domain, Range), the following relationships are
         * possible:
         * 
         * EQ -> EQ means Java dispatch works. (shadowed)
         * 
         * EQ -> LT means that the name is wrong;
         *          the (Java) EQ->EQ method must be included.
         *          (EQ->EQ cannot exist in (Fortress) subtype)
         *          
         * LT -> EQ means that there is an overloading.
         *          (EQ -> LT cannot exist in (Fortress) subtype; EQ->EQ can)
         *          
         * LT -> LT means that there is an overloading.
         *          EQ -> LT or EQ -> EQ can exist in subtype;
         *          LT -> EQ can exist in super, if it does,
         *          then it is covered in a diff relationship by EQ -> LT above.
         *          
         * EX -> ... means there is an excluding overloading
         *          
         * 
         * There may also be overloadings present in
         * the methods defined by this trait or object.
         * 
         * Forwarded methods are those that are in EQ -> LT relationship
         * with some super method.
         * 
         * Overload sets contain all methods in the subtype plus all the 
         * unshadowed, unforwarded methods from super.
         * 
         * As overloads, these are similar to function overloads, except that
         * the parameters come in 1-n instead of 0-(n-1), and the invocation
         * varies -- supertype invocation dispatches to the default-methods
         * class, subtype invocation goes, where? (to the static, if subtype
         * is a trait, otherwise, we need to dance the name out of the way).
         * 
         */
        

        for(Map.Entry<IdOrOpOrAnonymousName, Set<Functional>> ent : nameToFSets.entrySet())  {
            IdOrOpOrAnonymousName name = ent.getKey();
            Set<Functional> funcs = ent.getValue();
            
            // initial set of potential overloads is this trait/object's methods
            Set<Functional> perhapsOverloaded = new HashSet<Functional>(funcs);
            
            /* The inherited declarations of the name in the order of their places, so that the
             * bridges by which this type's own declarations narrow them are written in one order:
             * toConsiderFixed holds them in sets that iterate in the order of the Functionals'
             * identity hashes, so that two compiles of one source wrote them in two (R-996). */
            for (scala.Tuple3<Functional, StaticTypeReplacer, TraitType> overridden :
                byPlace(toConsiderFixed.getEmptyIfMissing(name))) {
                // toConsider.matchFirst(name)) {
                Functional super_func = overridden._1();
                StaticTypeReplacer super_inst = overridden._2();
                
                if (super_func instanceof ParametricOperator) {
                    // TODO -- substitute and compare, I think.
                    continue;
                }
                
                TraitType traitDeclaringMethod = overridden._3();
                if (typeAnalyzer.equiv(traitDeclaringMethod,currentTraitObjectType))
                    continue;
                
                /* A declaration that an override keeps this type from inheriting is no overload
                 * of its name here.  Where the override is this type's own, a method at the
                 * declaration's signature forwards to the override, as for a narrowing below;
                 * else the class of the type above that declares the override holds it. */
                Functional overriding = overriddenHere.get(super_func);
                if (overriding != null) {
                    if (funcs.contains(overriding)) {
                        checkOverrideCompilable(super_func, super_inst, overriding, oa);
                        generateForwardingFor(super_func, overriding, false, super_inst, null,
                                              currentTraitObjectType, currentTraitObjectType, true);
                    }
                    continue;
                }

                boolean shadowed = false;  // EQ -> EQ seen
                Functional shadowing_func = null;
                boolean narrowed = false;  // EQ -> LT seen
                Functional narrowed_func = null;
                
                Type raw_super_ret = oa.getRangeType(super_func);
                
                int super_self_index = NodeUtil.selfParameterIndex(super_func.parameters());
                Type raw_super_noself_domain = oa.getNoSelfDomainType(super_func);
                Type super_noself_domain_possibly_no_params = super_inst.replaceInEverything(raw_super_noself_domain);
                List<StaticParam> better_super_params = new ArrayList<StaticParam>();
                
                /*
                 * Combine all the static params for super, preferring the definitions from the
                 * subtype when names match (those may be narrower).
                 */
                for(StaticParam bsp : super_noself_domain_possibly_no_params.getInfo().getStaticParams()) {
                    boolean use_bsp = true;
                    for (StaticParam sp : currentTraitObjectDecl.getHeader().getStaticParams()) {
                        if (sp.getName().equals(bsp.getName())) {
                            better_super_params.add(sp);
                            use_bsp = false;
                            break;
                        }
                    }
                    if (use_bsp)
                        better_super_params.add(bsp);
                }
                for (StaticParam sp : currentTraitObjectDecl.getHeader().getStaticParams()) {
                    boolean use_sp = true;
                    for(StaticParam bsp : super_noself_domain_possibly_no_params.getInfo().getStaticParams()) {
                        if (sp.getName().equals(bsp.getName())) {
                            use_sp = false;
                            break;
                        }
                    }
                    if (use_sp)
                        better_super_params.add(sp);
                }

                Type super_noself_domain = STypesUtil.insertStaticParams(STypesUtil.clearStaticParams(super_noself_domain_possibly_no_params),
                        better_super_params);

                Type pre_super_ret = super_inst.replaceInEverything(raw_super_ret);
                
                Type super_ret = STypesUtil.insertStaticParams(STypesUtil.clearStaticParams(pre_super_ret),
                        better_super_params);
                //		    super_noself_domain_possibly_no_params.getInfo().getStaticParams().isEmpty() ?
//		    STypesUtil.insertStaticParams(super_noself_domain_possibly_no_params,     // Aha!  GLS 6/12/12
//						  currentTraitObjectDecl.getHeader().getStaticParams()) :
//		    super_noself_domain_possibly_no_params;

                for (Functional func : funcs) {
                    Type ret = local_inst.replaceInEverything(oa.getRangeType(func));
                    int self_index = NodeUtil.selfParameterIndex(func.parameters());
                    if (self_index != super_self_index) {
                        /*
                         * Not sure we see this ever; it is a bit of a mistake,
                         * and will require further tinkering when we sort out
                         * the overloads.  We DON'T want to attempt a type
                         * comparison of dissimilar-selfed functions.
                         */
                        continue; 
                    }
                    
                    /*
                     * See above comment -- I think this is the wrong instantiater,
                     * but it is not far wrong.
                     */
                    Type raw_noself_domain = oa.getNoSelfDomainType(func);
                    Type noself_domain = local_inst.replaceInEverything(raw_noself_domain);

                    // Classify potential override

                    /*
                     * Funny business with "self_index" --
                     *   the overloading oracle / type analyzer believes that
                     *   subtype_SELF more specific than supertype_SELF.
                     *   
                     *   This is not what we want for purposes of spotting
                     *   shadowing and collisions.
                     *  
                     */
                    if (DEBUG_OVERLOADED_METHOD_CHAINING && name.toString().contains("seq")) {
                      System.out.println("******* " + noself_domain.toStringReadable() + " { " + noself_domain.getInfo().getStaticParams() + " } "
                      + "\nvs super " + super_noself_domain.toStringReadable() + " { " + super_noself_domain.getInfo().getStaticParams() + " }");
                      System.out.println("** raw super is " + raw_super_noself_domain.toStringReadable() +
                      " { " + raw_super_noself_domain.getInfo().getStaticParams() + " }");

                      System.out.println("******* " + ret.toStringReadable() + " { " + ret.getInfo().getStaticParams() + " } "
                              + "\nvs super " + super_ret.toStringReadable() + " { " + super_ret.getInfo().getStaticParams() + " }");
                              System.out.println("** raw super is " + raw_super_ret.toStringReadable() +
                              " { " + raw_super_ret.getInfo().getStaticParams() + " }");
                      // super_noself_domain_possibly_no_params
                      System.out.println("** super pnp is " + super_noself_domain_possibly_no_params.toStringReadable() +
                              " { " + super_noself_domain_possibly_no_params.getInfo().getStaticParams() + " }");
                      System.out.println("** replacer is " + super_inst);
                      System.out.println("** better super params is { " + better_super_params + " }");
                        boolean d_a_le_b = oa.lteq(noself_domain, super_noself_domain) ;
                        boolean d_b_le_a = oa.lteq(super_noself_domain, noself_domain) ;
                        boolean r_a_le_b = oa.lteq(ret, super_ret);
                        boolean r_b_le_a = oa.lteq(super_ret, ret);
                        System.err.println("" + func + " ?? " + super_func + " " + d_a_le_b + d_b_le_a + r_a_le_b + r_b_le_a);
                      System.out.println("**** END");
                    }
                    boolean d_a_le_b = oa.lteq(noself_domain, super_noself_domain) ;
                    boolean d_b_le_a = oa.lteq(super_noself_domain, noself_domain) ;

                    boolean r_a_le_b = oa.lteq(ret, super_ret);
                    boolean r_b_le_a = oa.lteq(super_ret, ret);
                    
                    if (DEBUG_OVERLOADED_METHOD_CHAINING) {
                        System.err.println("" + func + " ?? " + super_func + " " + d_a_le_b + d_b_le_a + r_a_le_b + r_b_le_a);
                    }
                    
                    boolean schema_narrowed = false;
                    if (func.staticParameters().size() > 0) {
                        int selfIndex = ((HasSelfType)super_func).selfPosition();
                        String from_name = genericMethodName(super_func, selfIndex);
                        String to_name = genericMethodName(func, selfIndex);
                        schema_narrowed = ! from_name.equals(to_name);
                    } 

                    if (d_a_le_b && d_b_le_a) {
                        // equal domains
                        if (r_a_le_b) { // sub is LE
                            if (r_b_le_a) {
                                // eq
                                // note that GENERIC methods all have same Java return type,
                                // hence "equal".
                                if (schema_narrowed) {
                                    narrowed = true; // could "continue" here
                                    narrowed_func = func;
                                    if (DEBUG_OVERLOADED_METHOD_CHAINING)
                                        System.err.println("  "+ func + " schema-narrows " + super_func);
                                } else {
                                    shadowed = true; // could "continue" here
                                    shadowing_func = func;
                                    if (DEBUG_OVERLOADED_METHOD_CHAINING)
                                        System.err.println("  "+ func + " shadows " + super_func);
                                }

                            } else {
                                // lt
                                narrowed = true;
                                narrowed_func = func;
                                if (DEBUG_OVERLOADED_METHOD_CHAINING)
                                    System.err.println("  "+ func + " narrows " + super_func);

                            }
                        }
                    }
                }

                if (shadowed) {
                    /* Equal domains in Fortress, unequal JVM parameters: the super method
                     * over a type parameter takes the instance's tuple as one value, the body
                     * here takes its elements (paramTypeAtInstance).  A bridge joins them. */
                    if (joinsTupleElements(super_func, super_inst, shadowing_func))
                        generateForwardingFor(super_func, shadowing_func, false, super_inst, null,
                                              currentTraitObjectType, currentTraitObjectType, true);
                    continue;
                }
                if (narrowed) {
//		    System.out.println("generateForwardingFor:");
//		    System.out.println("  super_func = " + super_func);
//		    System.out.println("  narrowed_func = " + narrowed_func);
//		    System.out.println("  super_inst = " + super_inst);
//		    System.out.println("  currentTraitObjectType = " + currentTraitObjectType);
                    if (narrowed_func.staticParameters().size() > 0) {
                        if (DEBUG_OVERLOADED_METHOD_CHAINING)
                            System.err.println("Generic narrowing, " + narrowed_func + " narrows " + super_func);
                        genericNarrowingFinder(currentTraitObjectType, super_func, narrowed_func);
                    } else {
                        generateForwardingFor( super_func, narrowed_func, false, super_inst, null, currentTraitObjectType, currentTraitObjectType, true); // swapped
                    }
                    continue;
                }
                perhapsOverloaded.add((Functional)(((HasSelfType)super_func).instantiateTraitStaticParameters(ti.staticParameters(), super_inst)));  // GLS 3/12/2012
            }

            // need to refine the overloaded methods check because of exclusion
            MultiMap<Integer, Functional> partitionedByArgCount = partitionByMethodArgCount(oa, perhapsOverloaded);

            if (partitionedByArgCount.size() > 0 ) {
                
                overloadedMethods.put(name, partitionedByArgCount);
                if (DEBUG_OVERLOADED_METHOD_CHAINING)
                    System.err.println(" Method "+ name + " has overloads " + perhapsOverloaded);
            }
            // TODO now emit necessary overloads, if any.
            
        }
        return overloadedMethods;
    }

    /**
     * Returns the "Type" for the domain of a method, with self removed from
     * the parameter list, and the static parameters of the method itself
     * propagated onto the type (necessary for meaningful generic type
     * queries).
     * 
     * @param super_func
     * @param super_self_index
     * @return
     */
//    public Type selfEditedDomainType(Functional super_func, int super_self_index) {
//        return STypesUtil.insertStaticParams(fndeclToType(super_func, super_self_index).getDomain(), super_func.staticParameters());
//    }

    
    /* Large chunk of code removed here that was not being tested;
     * intent was to create erased methods for reference from functional
     * methods.  It may have been wrong-headed, and it was certainly
     * large and untested.
     */

    /**
     * Returns a list of parameter types, doing appropriate detupling of the
     * parameter type.
     * 
     * @param paramType
     * @return
     */
    private List<Type> normalizeParamsToList(Type paramType) {
        return paramType instanceof TupleType ? ((TupleType)paramType).getElements() : Useful.list(paramType);
    }

    private void addLineNumberInfo(ASTNode x) {
        addLineNumberInfo(mv, x);
    }

    private void addLineNumberInfo(CodeGenMethodVisitor m, ASTNode x) {
        org.objectweb.asm.Label bogus_label = new org.objectweb.asm.Label();
        m.visitLabel(bogus_label);
        Span span = NodeUtil.getSpan(x);
        SourceLoc begin = span.getBegin();
        m.visitLineNumber(begin.getLine(), bogus_label);
    }

    /**
     * @param x
     * @param arrow
     * @param pkgAndClassName
     * @param methodName
     */
    private void callStaticSingleOrOverloaded(FunctionalRef x,
            com.sun.fortress.nodes.Type arrow, String pkgAndClassName,
            String methodName) {

        debug("class = ", pkgAndClassName, " method = ", methodName );
        addLineNumberInfo(x);

        Pair<String, String> method_and_signature =
            resolveMethodAndSignature(x, arrow, methodName);

        /* A call of an api declaration that the api's cover drops names the api's
           uncovered declaration above it, whose header the exporting component holds as
           its dispatch method over its own declarations, and casts the result back to the
           call's type; the checker's choice and the call's type stay. */
        Pair<APIName, Function> above = arrow instanceof ArrowType ? coveredApiCallTarget(x) : null;
        if (above != null) {
            String sig = method_and_signature.second();
            String aboveSig = NamingCzar.jvmSignatureFor(above.second(), above.first());
            mv.visitMethodInsn(INVOKESTATIC, pkgAndClassName,
                    method_and_signature.first(), aboveSig);
            if (!sig.substring(sig.indexOf(')')).equals(aboveSig.substring(aboveSig.indexOf(')'))))
                InstantiatingClassloader.generalizedCastTo(mv,
                        NamingCzar.jvmTypeDesc(((ArrowType) arrow).getRange(), thisApi(), Flatten.Role.CAST_TARGET));
            return;
        }
        /* Where the api's uncovered declaration above is generic, the call names it at the
           instance that the dropped declaration's parameter types give it, as the export
           check's cover reads its return type, and as a call that wrote those static
           arguments would name it. */
        GenericCover g = arrow instanceof ArrowType ? coveredApiGenericCallTarget(x) : null;
        if (g != null) {
            callGenericCover(mv, g, method_and_signature.second(), ((ArrowType) arrow).getRange(), thisApi());
            return;
        }

        mv.visitMethodInsn(INVOKESTATIC, pkgAndClassName,
                method_and_signature.first(), method_and_signature.second());

    }

    /* Calls g's generic declaration at g's static arguments, with the arguments on m's
       stack, in place of a method of signature sig, and casts the result to range, a type
       of the api typesIn, where the two results differ. */
    private void callGenericCover(MethodVisitor m, GenericCover g, String sig, Type range, APIName typesIn) {
        String atSig = NamingCzar.jvmTypeDesc(arrowAt(g.w, g.args), component.getName(), Flatten.Role.METHOD);
        String template = Naming.genericFunctionPkgClass(NamingCzar.javaPackageClassForApi(g.api),
                NamingCzar.idOrOpToString(g.w.name()),
                NamingCzar.instantiatedGenericDecoration(g.args, thisApi()),
                NamingCzar.makeArrowDescriptor(g.w.parameters(), g.w.getReturnType().unwrap(), g.api));
        m.visitMethodInsn(INVOKESTATIC, template, Naming.APPLIED_METHOD, atSig);
        if (!sig.substring(sig.indexOf(')')).equals(atSig.substring(atSig.indexOf(')'))))
            InstantiatingClassloader.generalizedCastTo(m,
                    NamingCzar.jvmTypeDesc(range, typesIn, Flatten.Role.CAST_TARGET));
    }

    /* The arrow type of the generic declaration f at the static arguments args. */
    private static ArrowType arrowAt(Functional f, List<StaticArg> args) {
        StaticTypeReplacer inst = new StaticTypeReplacer(f.staticParameters(), args);
        Span span = f.getSpan();
        return NodeFactory.makeArrowType(span, inst.replaceIn(NodeUtil.getParamType(f.parameters(), span)),
                inst.replaceIn(f.getReturnType().unwrap()));
    }

    /* An api's generic declaration w that covers a plain declaration of the api, with the
       static arguments at which w takes that declaration's parameter types. */
    private static final class GenericCover {
        final APIName api;
        final Function w;
        final List<StaticArg> args;
        GenericCover(APIName api, Function w, List<StaticArg> args) {
            this.api = api; this.w = w; this.args = args;
        }
    }

    /* For a call that names one declaration of an api, without static arguments, the
       generic declaration that genericCoverAbove gives for it; else null. */
    private GenericCover coveredApiGenericCallTarget(FunctionalRef x) {
        if (!x.getStaticArgs().isEmpty() || x.getNames().size() != 1) return null;
        IdOrOp n = x.getNames().get(0);
        if (n.getApiName().isNone()) return null;
        APIName a = n.getApiName().unwrap();
        ApiIndex ai = env.apis().get(a);
        if (ai == null) return null;
        Set<Function> ds = ai.functions().matchFirst(NodeFactory.makeLocalIdOrOp(n));
        return ds.size() == 1 ? genericCoverAbove(a, ds.iterator().next()) : null;
    }

    /* For a plain declaration d of the api a, which the api's cover drops below a generic
       declaration w that has no varargs parameter: w with the static arguments at which it
       takes d's parameter types, found as the export check finds them for w's return type
       (ExportChecker, returnBelowAtInstance); else null. */
    private GenericCover genericCoverAbove(APIName a, Functional d) {
        ApiIndex ai = env.apis().get(a);
        if (ai == null || !plainForCover(d)) return null;
        Set<Function> all = ai.functions().matchFirst(NodeFactory.makeLocalIdOrOp(((DeclaredFunction) d).name()));
        if (all.size() < 2 || !all.contains(d)) return null;
        Function w = ExportChecker.uncoveredAbove(typeAnalyzer, all, (Function) d);
        if (!(w instanceof DeclaredFunction) || w.staticParameters().isEmpty()) return null;
        for (Param p : w.parameters())
            if (NodeUtil.isVarargsParam(p)) return null;
        scala.Option<ArrowType> da = STypesUtil.makeArrowFromFunctional(d, true);
        scala.Option<ArrowType> wa = STypesUtil.makeArrowFromFunctional(w, true);
        if (da.isEmpty() || wa.isEmpty()) return null;
        TypeSchemaAnalyzer sa = new TypeSchemaAnalyzer(typeAnalyzer);
        scala.Option<scala.Tuple2<Type, scala.collection.immutable.List<StaticArg>>> solved =
            sa.subEDsolution(sa.makeDomainWithSelfFromArrow(da.get()), sa.makeDomainWithSelfFromArrow(wa.get()));
        if (solved.isEmpty()) return null;
        List<StaticArg> args = new ArrayList<StaticArg>();
        for (scala.collection.Iterator<StaticArg> it = solved.get()._2().iterator(); it.hasNext(); ) {
            StaticArg sarg = it.next();
            if (sarg instanceof TypeArg && STypesUtil.hasInferenceVars(((TypeArg) sarg).getTypeArg())) return null;
            args.add(sarg);
        }
        if (args.size() != w.staticParameters().size()) return null;
        return new GenericCover(a, w, args);
    }

    /* For a call that names one declaration d of an api, without static arguments: the
       api's declaration that apiDeclarationAbove gives for d, with the api; else null. */
    private Pair<APIName, Function> coveredApiCallTarget(FunctionalRef x) {
        if (!x.getStaticArgs().isEmpty() || x.getNames().size() != 1) return null;
        IdOrOp n = x.getNames().get(0);
        if (n.getApiName().isNone()) return null;
        APIName a = n.getApiName().unwrap();
        ApiIndex ai = env.apis().get(a);
        if (ai == null) return null;
        Set<Function> ds = ai.functions().matchFirst(NodeFactory.makeLocalIdOrOp(n));
        if (ds.size() != 1) return null;
        Function w = apiDeclarationAbove(a, ds.iterator().next());
        return w == null ? null : new Pair<APIName, Function>(a, w);
    }

    /* The api declarations that apiDeclarationAbove has answered, by api and declaration. */
    private final Map<Functional, Function> coverAnswers = new HashMap<Functional, Function>();

    /*
     * Where the declaration d of the api api is one that the api's cover drops, the api's
     * uncovered declaration above it, by the export check's own cover
     * (ExportChecker.uncoveredAbove): the export check asks of every component that exports
     * the api a declaration at its header, the component's dispatch method over its own
     * declarations below it.  Null where d is no such declaration, and where d or the one
     * above it is not a plain function: a functional method, a generic declaration, a
     * varargs declaration, or a pair whose JVM parameters differ in number, as a tuple
     * parameter's elements do.
     */
    Function apiDeclarationAbove(APIName api, Functional d) {
        if (!(d instanceof DeclaredFunction)) return null;
        if (coverAnswers.containsKey(d)) return coverAnswers.get(d);
        Function w = null;
        ApiIndex ai = env.apis().get(api);
        if (ai != null) {
            Set<Function> all = ai.functions().matchFirst(NodeFactory.makeLocalIdOrOp(((DeclaredFunction) d).name()));
            if (all.size() > 1 && all.contains(d))
                w = ExportChecker.uncoveredAbove(typeAnalyzer, all, (Function) d);
            if (w != null && (w == d || !plainForCover(d) || !plainForCover(w)
                    || NamingCzar.parseArgs(Naming.mangleMethodSignature(NamingCzar.jvmSignatureFor(d, api))).size()
                       != NamingCzar.parseArgs(Naming.mangleMethodSignature(NamingCzar.jvmSignatureFor(w, api))).size()))
                w = null;
        }
        coverAnswers.put(d, w);
        return w;
    }

    private static boolean plainForCover(Functional f) {
        if (!(f instanceof DeclaredFunction) || !f.staticParameters().isEmpty()) return false;
        for (Param p : f.parameters())
            if (NodeUtil.isVarargsParam(p)) return false;
        return true;
    }

    /**
     * @param x
     * @param arrow
     * @param methodName
     * @return
     * @throws Error
     */
    private Pair<String, String> resolveMethodAndSignature(ASTNode x,
            com.sun.fortress.nodes.Type arrow, String methodName) throws Error {
        Pair<String, String> method_and_signature = null;
        String signature = null;

        if ( arrow instanceof ArrowType ) {
            // TODO should this be non-colliding single name instead?
            // answer depends upon how intersection types are normalized.
            // conservative answer is "no".
            // methodName = Naming.mangleIdentifier(methodName);
            signature = NamingCzar.jvmTypeDesc(arrow, component.getName(), Flatten.Role.METHOD);

        } else if (arrow instanceof IntersectionType) {
            IntersectionType it = (IntersectionType) arrow;
            methodName = OverloadSet.actuallyOverloaded(it, paramCount) ?
                    OverloadSet.oMangle(methodName) : methodName;

            signature = OverloadSet.getSignature(it, paramCount, typeAnalyzer);

        } else {
                throw sayWhat( x, "Neither arrow nor intersection type: " + arrow );
        }
        return new Pair<String,String>(methodName, signature);
    }

    // paramCount communicates this information from call to function reference,
    // as it's needed to determine type descriptors for methods.
    private int paramCount = -1;

    /**
     * @param y
     */
    private void pushInteger(int y) {
        switch (y) {
        case 0:
            mv.visitInsn(ICONST_0);
            break;
        case 1:
            mv.visitInsn(ICONST_1);
            break;
        case 2:
            mv.visitInsn(ICONST_2);
            break;
        case 3:
            mv.visitInsn(ICONST_3);
            break;
        case 4:
            mv.visitInsn(ICONST_4);
            break;
        case 5:
            mv.visitInsn(ICONST_5);
            break;
        default:
            mv.visitLdcInsn(y);
            break;
        }

    }

    private void allSayWhats() {
        return; // This is a great place for a breakpoint!
    }

    private CompilerError sayWhat(ASTNode x) {
        allSayWhats();
        return new CompilerError(x, "Can't compile " + x);
    }

    private CompilerError sayWhat(Node x) {
        if (x instanceof ASTNode)
            throw sayWhat((ASTNode) x);
        allSayWhats();
        return new CompilerError("Can't compile " + x);
    }

    private CompilerError sayWhat(ASTNode x, String message) {
        allSayWhats();
        return new CompilerError(x, message + " node = " + x);
    }

    private void debug(Object... message){
        Debug.debug(Debug.Type.CODEGEN,1,message);
    }

    private void doStatements(List<Expr> stmts) {
        int onStack = 0;
        if (stmts.isEmpty()) {
            pushVoid();
            return;
        }
        for ( Expr e : stmts ) {
            popAll(mv, onStack);
            e.accept(this);
            onStack = 1;
            // TODO: can we have multiple values on stack in future?
            // Whither primitive types?
            // May require some tracking of abstract stack state.
            // For now we always have 1 pointer on stack and this doesn't
            // matter.
        }
    }

    /*
     * The abrupt path of a group of forked arms, whose code starts at
     * groupStart and ends here.  A group completes only when each of its
     * threads has (Specification/basic/evaluation/parallelism.tex, section
     * "Threads and Parallelism"): where arm 0 or a join throws, the handler
     * waits for every arm that was forked, and then throws that exception on.
     * The joins run in the arms' order and each throws what its arm threw,
     * so the exception caught is that of the first arm, in that order, that
     * threw.  An arm that was never forked is not run.  Where the exception
     * is an error of the JVM itself, as a stack overflow, the handler first
     * takes back the arms that have not started, last forked first, so that
     * they are not run on a stack or a heap that the error found exhausted;
     * it then joins the rest.  The task locals stay live until the handler
     * has read them.  The table entry is written after the code that it
     * covers, so that a handler inside an arm comes first.
     */
    private void joinForkedArms(Label groupStart, String[] tasks, int[] taskVars,
                                boolean[] inLine, int[] gammaHigh, int[] gammaLow) {
        final int n = tasks.length;
        Label groupEnd = new Label();
        Label handler = new Label();
        Label done = new Label();

        mv.visitLabel(groupEnd);
        mv.visitJumpInsn(GOTO, done);

        mv.visitLabel(handler);
        int thrown = mv.createCompilerLocal("thrown", "Ljava/lang/Throwable;");
        mv.visitVarInsn(ASTORE, thrown);
        // An error of the JVM itself: the arms that have not started are taken back.
        Label joins = new Label();
        mv.visitVarInsn(ALOAD, thrown);
        mv.visitTypeInsn(INSTANCEOF, "java/lang/VirtualMachineError");
        mv.visitJumpInsn(IFEQ, joins);
        for (int i = n - 1; i >= 1; i--) {
            Label none = new Label();
            mv.visitVarInsn(ALOAD, taskVars[i]);
            mv.visitJumpInsn(IFNULL, none);     // an arm in line has no task
            mv.visitVarInsn(ALOAD, taskVars[i]);
            mv.visitMethodInsn(INVOKEVIRTUAL, tasks[i], "unforkIfNotStarted", "()V");
            mv.visitLabel(none);
        }
        mv.visitLabel(joins);
        for (int i = 1; i < n; i++) {
            Label none = new Label();
            mv.visitVarInsn(ALOAD, taskVars[i]);
            mv.visitJumpInsn(IFNULL, none);
            mv.visitVarInsn(ALOAD, taskVars[i]);
            mv.visitMethodInsn(INVOKEVIRTUAL, tasks[i], "joinIfForked", "()V");
            mv.visitLabel(none);
        }
        mv.visitVarInsn(ALOAD, thrown);
        mv.disposeCompilerLocal(thrown);
        mv.visitInsn(ATHROW);

        mv.visitLabel(done);
        mv.visitTryCatchBlock(groupStart, groupEnd, handler, "java/lang/Throwable");

        // Most recently created first.
        for (int i = 1; i < n; i++) {
            if (inLine[i]) {
                mv.disposeCompilerLocal(gammaLow[i]);
                mv.disposeCompilerLocal(gammaHigh[i]);
            }
            mv.disposeCompilerLocal(taskVars[i]);
        }
    }

    /*
     * An arm of a group, after the first, that no task was made for (BaseTask.armInLine): it
     * runs here, at its join, as arm 0 runs, under a stand-in for its task that takes the
     * pedigree and transaction that the task would have taken (BaseTask.enterArmInLine), its
     * pedigree's value taken at the group's start (BaseTask.childGamma, in gammaHigh and
     * gammaLow, two int locals), and the name of its task class for the task trace; the
     * task that was current is current again by any way out of the arm, as joinOrRun restores
     * it.  The handler's entry is written after the code that it covers, so that a handler
     * inside the arm comes first.
     */
    private void runArmInLine(Expr arm, Type domain, int gammaHigh, int gammaLow, String task) {
        final String baseTaskDesc = NamingCzar.descFortressBaseTask;
        int saved = mv.createCompilerLocal("armInLine$saved", baseTaskDesc);
        mv.visitVarInsn(ILOAD, gammaHigh);
        mv.visitVarInsn(ILOAD, gammaLow);
        mv.visitFieldInsn(GETSTATIC, task, TASK_TRACE_NAME, NamingCzar.descString);
        mv.visitMethodInsn(INVOKESTATIC, NamingCzar.fortressBaseTask, "enterArmInLine",
                           "(II" + NamingCzar.descString + ")" + baseTaskDesc);
        mv.visitVarInsn(ASTORE, saved);
        Label start = new Label();
        Label end = new Label();
        Label handler = new Label();
        Label done = new Label();
        mv.visitLabel(start);
        receiveAt(arm, domain);
        arm.accept(this);
        mv.visitLabel(end);
        mv.visitVarInsn(ALOAD, saved);
        mv.visitMethodInsn(INVOKESTATIC, NamingCzar.fortressBaseTask, "leaveArmInLine", "(" + baseTaskDesc + ")V");
        mv.visitJumpInsn(GOTO, done);
        mv.visitLabel(handler);
        mv.visitVarInsn(ALOAD, saved);
        mv.visitMethodInsn(INVOKESTATIC, NamingCzar.fortressBaseTask, "leaveArmInLine", "(" + baseTaskDesc + ")V");
        mv.visitInsn(ATHROW);
        mv.visitLabel(done);
        mv.visitTryCatchBlock(start, end, handler, null);
        mv.disposeCompilerLocal(saved);
    }

    /*
     * Whether an arm can run in line at its join (runArmInLine): where it holds no construct
     * whose handler goes on with the operand stack that the handler clears, a try, a label
     * block or an atomic block or expression (ledger R-322), since the results of the arms
     * before it can be on the stack there.  Its task class is made all the same.
     */
    private static boolean mayRunInLine(Expr arm) {
        final boolean[] handler = { false };
        arm.accept(new com.sun.fortress.nodes.NodeDepthFirstVisitor_void() {
            @Override public void forTry(Try x) { handler[0] = true; }
            @Override public void forLabel(com.sun.fortress.nodes.Label x) { handler[0] = true; }
            @Override public void forAtomicExpr(com.sun.fortress.nodes.AtomicExpr x) { handler[0] = true; }
            @Override public void forTryAtomicExpr(com.sun.fortress.nodes.TryAtomicExpr x) { handler[0] = true; }
            @Override public void forBlock(Block x) {
                if (x.isAtomicBlock()) handler[0] = true;
                else super.forBlock(x);
            }
        });
        return !handler[0];
    }

    private void genParallelExprs(List<? extends Expr> args, Type domain_type, List<VarCodeGen> vcgs, boolean clearStackAtEnd) {
        final int n = args.size();
        if (n <= 0) return;
        
        List<Type> domain_types;
        if (NodeUtil.isVoidType(domain_type)) {
            domain_types = new ArrayList<Type>();
            for (int i = 0; i < n; i++)
                domain_types.add(domain_type);
        } else if (args.size() != 1 && domain_type instanceof TupleType) {
            TupleType tdt = (TupleType) domain_type;
            domain_types = tdt.getElements();
        } else {
            domain_types = Collections.singletonList(domain_type);
        }
        
        String [] tasks = new String[n];
        String [] results = new String[n];
        int [] taskVars = new int[n];
        boolean [] inLine = new boolean[n];
        int [] gammaHigh = new int[n];
        int [] gammaLow = new int[n];

        if (vcgs != null && vcgs.size() != n) {
            System.out.println("vcgs size = " + vcgs.size() + " n = " + n);
            throw sayWhat(args.get(0), "Internal error: number of args does not match number of consumers.");
        }

        // Push arg tasks from right to left, so
        // that local evaluation of args will proceed left to right.
        // IMPORTANT: ALWAYS fork and join stack fashion,
        // ie always join with the most recent fork first.
        for (int i = n-1; i > 0; i--) {
            Expr arg = args.get(i);
            // Make sure arg has type info (we'll need it to generate task)
            Option<Type> ot = NodeUtil.getExprType(arg);
            if (!ot.isSome())
                throw sayWhat(arg, "Missing type information for argument " + arg);
            Type t = ot.unwrap();
            /* An overloaded name as a value has an intersection type, which no class names:
               its task holds the closure at the arrow type that receives it (forFnRef). */
            if (t instanceof IntersectionType && arg instanceof FnRef && domain_types.get(i) instanceof ArrowType)
                t = domain_types.get(i);
            String tDesc = NamingCzar.jvmTypeDesc(t, component.getName(), Flatten.Role.ELEMENT);
            // Find free vars of arg
            List<VarCodeGen> freeVars = getFreeVars(arg);
            BASet<VarType> fvts = fvt.freeVarTypes(arg);

            // Generate descriptor for init method of task
            String init = taskConstructorDesc(freeVars);

            receiveAt(arg, domain_types.get(i));
            String task = delegate(arg, tDesc, init, freeVars, fvts);
            tasks[i] = task;
            results[i] = tDesc;
            int taskVar = mv.createCompilerLocal(task, // Naming.mangleIdentifier(task),
                                                 Naming.internalToDesc(task));
            taskVars[i] = taskVar;

            /* Where forkIfProfitable would not fork the arm, no task is made: the arm runs
               in line at its join (runArmInLine), as joinOrRun would run it, with the
               pedigree's value that the task's constructor would have taken here. */
            inLine[i] = mayRunInLine(arg);
            Label made = new Label();
            if (inLine[i]) {
                gammaHigh[i] = mv.createCompilerLocal("armInLine$gammaHigh", "I");
                gammaLow[i] = mv.createCompilerLocal("armInLine$gammaLow", "I");
                Label make = new Label();
                mv.visitMethodInsn(INVOKESTATIC, NamingCzar.fortressBaseTask, "armInLine", "()Z");
                mv.visitJumpInsn(IFEQ, make);
                mv.visitMethodInsn(INVOKESTATIC, NamingCzar.fortressBaseTask, "childGamma", "()J");
                mv.visitInsn(DUP2);
                mv.visitInsn(L2I);
                mv.visitVarInsn(ISTORE, gammaLow[i]);
                mv.visitIntInsn(BIPUSH, 32);
                mv.visitInsn(LUSHR);
                mv.visitInsn(L2I);
                mv.visitVarInsn(ISTORE, gammaHigh[i]);
                mv.visitInsn(ACONST_NULL);
                mv.visitVarInsn(ASTORE, taskVar);
                mv.visitJumpInsn(GOTO, made);
                mv.visitLabel(make);
                mv.visitInsn(ICONST_0);           // a made task's arm reads neither
                mv.visitVarInsn(ISTORE, gammaLow[i]);
                mv.visitInsn(ICONST_0);
                mv.visitVarInsn(ISTORE, gammaHigh[i]);
            }
            constructWithFreeVars(task, freeVars, init);

            mv.visitInsn(DUP);
            mv.visitVarInsn(ASTORE, taskVar);
            mv.visitMethodInsn(INVOKEVIRTUAL, task, "forkIfProfitable", "()V");
            if (inLine[i]) mv.visitLabel(made);
        }

        // The group's code: arg 0 and the joins.  Where it completes
        // abruptly, joinForkedArms waits for the arms that were forked.
        Label groupStart = new Label();
        if (n > 1) mv.visitLabel(groupStart);

        // arg 0 gets compiled in place, rather than turned into work.
        receiveAt(args.get(0), domain_types.get(0));
        args.get(0).accept(this);
        conditionallyCastParameter(args.get(0), domain_types.get(0));
        if (vcgs != null) vcgs.get(0).assignValue(mv);
        if (clearStackAtEnd) popAll(mv, 0); 

        // join / perform work locally left to right, leaving results on stack.
        for (int i = 1; i < n; i++) {
            int taskVar = taskVars[i];
            Label inLineArm = new Label();
            Label joined = new Label();
            mv.visitVarInsn(ALOAD, taskVar);
            if (inLine[i]) {
                mv.visitInsn(DUP);
                mv.visitJumpInsn(IFNULL, inLineArm);
            }
            mv.visitInsn(DUP);
            String task = tasks[i];
            mv.visitMethodInsn(INVOKEVIRTUAL, task, "joinOrRun", "()V");
            mv.visitFieldInsn(GETFIELD, task, "result", results[i]);
            if (inLine[i]) {
                mv.visitJumpInsn(GOTO, joined);
                mv.visitLabel(inLineArm);
                mv.visitInsn(POP);
                runArmInLine(args.get(i), domain_types.get(i), gammaHigh[i], gammaLow[i], task);
                mv.visitLabel(joined);
            }
            conditionallyCastParameter(args.get(i), domain_types.get(i));
            if (vcgs != null) vcgs.get(i).assignValue(mv);
            if (clearStackAtEnd) popAll(mv, 1);  // URGH!!!  look into better stack management...            
        }

        if (n > 1) joinForkedArms(groupStart, tasks, taskVars, inLine, gammaHigh, gammaLow);
    }

    /*
     * label and exit (Specification/basic/expressions/label.tex, section
     * "Label and Exit").  An exit completes abruptly: it throws a LabelExit
     * that names the evaluation of the label block that it leaves, and the
     * block's handler takes the exits that name its own evaluation and throws
     * every other on.  The evaluation's identity is an immutable local of
     * the block under the label's name, which the checker lets no variable
     * in scope share; so a function expression or a task whose body exits
     * holds it as it holds any variable of the block, and an exit reaches
     * its label from a loop's body, through the library's code and from
     * another task.  A group of forked arms joins its arms before the exit
     * passes it (joinForkedArms), and no catch clause takes it, since it is
     * no FException.  The evaluation records that it has completed, by any
     * way out of the block; an exit from it after that throws the library's
     * LabelException, an FException (LabelExit.of).
     */
    private static final String LABEL_EXIT = "com/sun/fortress/runtimeSystem/LabelExit";
    private static final String LABEL_EXIT_TARGET = LABEL_EXIT + "$Target";

    public void forLabel(com.sun.fortress.nodes.Label x) {
        debug("forLabel ", x);
        Id name = x.getName();

        // The identity of this evaluation of the block.
        mv.visitTypeInsn(NEW, LABEL_EXIT_TARGET);
        mv.visitInsn(DUP);
        mv.visitMethodInsn(INVOKESPECIAL, LABEL_EXIT_TARGET, "<init>", "()V");
        VarCodeGen target =
            new VarCodeGen.LocalVar(name, NodeFactory.makeAnyType(NodeUtil.getSpan(name)), this);
        target.assignValue(mv);

        Label start = new Label();
        Label end = new Label();
        Label handler = new Label();
        Label done = new Label();

        // The label's name is in scope in the body only.
        CodeGen cg = new CodeGen(this);
        cg.addLocalVar(target);
        mv.visitLabel(start);
        x.getBody().accept(cg);
        mv.visitLabel(end);
        target.pushValue(mv);
        mv.visitMethodInsn(INVOKESTATIC, LABEL_EXIT, "completed", "(Ljava/lang/Object;)V");
        mv.visitJumpInsn(GOTO, done);

        // After the body's code, so that the entry of a label, a try or an
        // atomic block nested in the body comes first in the exception table.
        // It takes every throw, so that the evaluation records its completion.
        mv.visitTryCatchBlock(start, end, handler, null);

        // The exit's value is the block's, at the block's type; any other throw goes on.
        mv.visitLabel(handler);
        target.pushValue(mv);
        mv.visitMethodInsn(INVOKESTATIC, LABEL_EXIT, "leave",
                           "(Ljava/lang/Throwable;Ljava/lang/Object;)Ljava/lang/Object;");
        Option<Type> labelType = x.getInfo().getExprType();
        if (labelType.isNone())
            throw sayWhat(x, "Missing type information for a label block");
        if (!(labelType.unwrap() instanceof BottomType))
            InstantiatingClassloader.generalizedCastTo(mv,
                NamingCzar.jvmTypeDesc(labelType.unwrap(), thisApi(), Flatten.Role.CAST_TARGET));

        mv.visitLabel(done);
        target.outOfScope(mv);
    }

    public void forExit(com.sun.fortress.nodes.Exit x) {
        debug("forExit ", x);
        // The disambiguator gives every exit its target.
        if (x.getTarget().isNone())
            throw sayWhat(x, "An exit without a target");
        VarCodeGen target = getLocalVarOrNull(x.getTarget().unwrap());
        if (target == null)
            throw sayWhat(x, "An exit whose label is not in scope");

        // The with value first, so that nothing of the exit is on the
        // operand stack while it is evaluated.
        if (x.getReturnExpr().isSome())
            x.getReturnExpr().unwrap().accept(this);
        else
            pushVoid();
        target.pushValue(mv);
        mv.visitMethodInsn(INVOKESTATIC, LABEL_EXIT, "of",
                           "(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Error;");
        mv.visitInsn(ATHROW);
    }

    public void defaultCase(Node x) {
        throw sayWhat(x);
    }

    public void forImportStar(ImportStar x) {
        // do nothing, don't think there is any code go generate
    }

    public void forAssignment(Assignment x) {
        List<Lhs> lhs_list = x.getLhs();
        if (lhs_list.size() != 1)
            throw new RuntimeException(" Can't do multiple assignments yet");
        Lhs lhs = lhs_list.get(0);
        if (! (lhs instanceof VarRef))
            throw new RuntimeException(" Can't do anything other than VarRefs");
        Option<FunctionalRef> assignOp = x.getAssignOp();
        if (assignOp.isSome())
            throw new RuntimeException(" Can't handle special assignments");

        List<CompoundAssignmentInfo> assignmentInfos = x.getAssignmentInfos();
        if (assignmentInfos.size() > 0)
            throw new RuntimeException(" Can't handle compound assigments");

        Expr rhs = x.getRhs();

        rhs.accept(this);
        VarRef vr = (VarRef) lhs;
        Id var = vr.getVarId();
        VarCodeGen r = getLocalVarOrNull(var);

        if (r != null) {
            // A function to the variable's type, as a declaration casts its first value.
            if (r.fortressType instanceof ArrowType)
                conditionallyCastParameter(rhs, r.fortressType);
            r.assignValue(this.mv);
        }
        // All statements need to leave a value on the stack.
        pushVoid();
    }


    public void forBlockHelper(Block x) {
        boolean oldInABlock = inABlock;
        inABlock = true;
        debug("forBlock ", x);
        doStatements(x.getExprs());
        inABlock=oldInABlock;
    }

    /** The body of an atomic block and its commit, inside the transaction that forAtomicBlock began. */
    public void forAtomicBlockHelper(Block x) {
        forBlockHelper(x);
        mv.visitMethodInsn(INVOKESTATIC, NamingCzar.fortressBaseTask, 
                           "endTransaction", "()V");
    }

    public void forAtomicBlock(Block x) {
        Label start = new Label();
        Label end = new Label();
        Label exit = new Label();
        Label handler = new Label();
        Label startOver = new Label();

        mv.visitLabel(startOver);
        mv.visitMethodInsn(INVOKESTATIC, 
                           NamingCzar.fortressBaseTask, 
                           "startTransaction", "()V");     
        mv.visitLabel(start);
        mv.atomicDepth++;
        forAtomicBlockHelper(x);
        mv.atomicDepth--;
        mv.visitLabel(end);
        mv.visitJumpInsn(GOTO, exit);

        // The JVM takes the first entry of the exception table that covers a throw, so the entry
        // is written after the body's code: the entry of an atomic block or a try nested in the
        // body is then before this one.  The entry takes every exception.
        mv.visitTryCatchBlock(start, end, handler, null);

        // Exception Handler: the transaction ends.  leaveTransaction returns for an abort of
        // this block's own transaction, and throws on what leaves the block.
        mv.visitLabel(handler);
        mv.visitMethodInsn(INVOKESTATIC, NamingCzar.fortressBaseTask, 
                           "leaveTransaction", "(Ljava/lang/Throwable;)V");
        // Wait a randomized exponential amount of time after an error
        mv.visitMethodInsn(INVOKESTATIC, NamingCzar.fortressBaseTask,
                           "delayTransaction", "()V");
        mv.visitJumpInsn(GOTO, startOver);

        // Exit
        mv.visitLabel(exit);
    }

    /** An atomic expression over a body that is no do block: the code of the atomic block that
     *  holds the body alone, which is what the parser makes of atomic do e end. */
    public void forAtomicExpr(com.sun.fortress.nodes.AtomicExpr x) {
        Expr body = x.getExpr();
        forAtomicBlock(ExprFactory.makeBlock(NodeUtil.getSpan(x), NodeUtil.getExprType(x), true, true,
                                             Collections.<Expr>singletonList(body)));
    }


    public void forBlock(Block x) {
        if (x.isAtomicBlock()) {
            forAtomicBlock(x);
        } else {
            forBlockHelper(x);
        }
    }

// I took a stab at this, but got stuck on the comparison operator.
//   public void forCaseExpr(CaseExpr x) {
//         debug( " forCaseExpr:", x);
//         System.out.println("ForCaseExpr: x = " + x + 
//                            " param = " + x.getParam() + 
//                            " compare = " + x.getCompare() + 
//                            " _equalsOp = " + x.getEqualsOp() +
//                            " _inOp = " + x.getInOp() + 
//                            " clauses = " + x.getClauses() +
//                            " else = " + x.getElseClause());

//         if (x.getParam().isNone()) {
//             throw new RuntimeException("NYI: forCaseExpr with null param");
//         } else if (x.getCompare().isSome()) {
//             throw new RuntimeException("Only default CMP for now ");
//         }

//         Label done = new Label();
//         for (CaseClause c : x.getClauses()) {
//             System.out.println("CaseClause: " + c +
//                                " Match Clause = " + c.getMatchClause() +
//                                " Body = " + c.getBody() + 
//                                " Op = " + c.getOp());

//             Label next = new Label();
//             Label end = new Label();
//             x.getParam().unwrap().accept(this);
//             c.getMatchClause().accept(this);
            
            
//             mv.visitJumpInsn(IF_EQ, next);
//             mv.visitJumpInsn(GOTO, end);
//             mv.visitLabel(next);
//             c.getBody().accept(this);
//             mv.visitJumpInsn(GOTO, done);
//             mv.visitLabel(end);
//         }
//         if (x.getElseClause().isSome())
//             x.getElseClause().unwrap().accept(this);

//         mv.visitMethodInsn(INVOKESTATIC,
//                             NamingCzar.internalFortressVoid, NamingCzar.make,
//                             NamingCzar.voidToFortressVoid);

//         mv.visitLabel(done);
//     }

    public void forChainExpr(ChainExpr x) {
        throw sayWhat(x, "ChainExpr should have been desugared earlier");
//         debug( "forChainExpr", x);
//         Expr first = x.getFirst();
//         List<Link> links = x.getLinks();
//         debug( "forChainExpr", x, " about to call accept on ",
//                first, " of class ", first.getClass());
//         first.accept(this);
//         Iterator<Link> i = links.iterator();
//         if (links.size() != 1)
//             throw new CompilerError(x, x + "links.size != 1");
//         Link link = i.next();
//         link.getExpr().accept(this);
//         debug( "forChainExpr", x, " about to call accept on ",
//                link.getOp(), " of class ", link.getOp().getClass());
//         int savedParamCount = paramCount;
//         try {
//             // TODO is this the general formula?
//             paramCount = links.size() + 1;
//             link.getOp().accept(this);
//         } finally {
//             paramCount = savedParamCount;
//         }

//         debug( "We've got a link ", link, " an op ", link.getOp(),
//                " and an expr ", link.getExpr(), " What do we do now");
    }

    /*
     * The declarations of a component, a trait or an object, each compiled by itself: one that is refused is noted, and
     * those after it are compiled by a copy of the visitor as it was before the first, without the numerals' places of
     * the refused one, so that nothing of it is left.
     */
    private final class EachDeclaration {
        private final CodeGen before = new CodeGen(CodeGen.this);
        private CodeGen now = CodeGen.this;
        private boolean refusedAny = false;

        boolean accepts(Node declaration, java.util.function.Consumer<CodeGen> step) {
            int places = numeralCoercionSites.size();
            try {
                step.accept(now);
                return true;
            } catch (RuntimeException | Error e) {
                refusals.add(declaration, e);
                refusedAny = true;
                now = new CodeGen(before);
                if (numeralCoercionSites.size() > places)
                    numeralCoercionSites.subList(places, numeralCoercionSites.size()).clear();
                return false;
            }
        }

        /** The members of a type are over: where one was refused, so is the type. */
        void end() {
            if (refusedAny) throw new Refusals.Noted();
        }
    }

    /* The fields' initial values one by one, after their constructor was refused at one, so that each other one that is
     * refused is noted too. */
    private void fieldsAlone() {
        if (instanceFields == null) return;
        EachDeclaration each = new EachDeclaration();
        for (Expr init : instanceFields.getFieldInitializers()) each.accepts(init, g -> init.accept(g));
        each.end();
    }

    public void forComponent(Component x) {
        debug("forComponent ",x.getName(),NodeUtil.getSpan(x));

        for ( Import i : x.getImports() ) {
            i.accept(this);
        }

        // determineOverloadedNames(x.getDecls() );

        // Must do this first, to get local decls right.
        topLevelOverloadedNamesAndSigs = generateTopLevelOverloads(thisApi(), topLevelOverloads, typeAnalyzer, cw, this, OverloadSet.localFactory);

        // Each overload set that the overload rewrite declares, built once, before the code
        // that names it (genericTemplate).
        EachDeclaration sets = new EachDeclaration();
        for (Decl d : x.getDecls())
            if (d instanceof _RewriteFnOverloadDecl && !sets.accepts(d, g -> g.rewrittenSet((_RewriteFnOverloadDecl) d)))
                refusals.unprepared((_RewriteFnOverloadDecl) d);

        /* Need wrappers for the API, too. */

        // Must process top-level values next to make sure fields end up in scope.
        // Every top-level variable's binding is registered before any code is
        // generated, because an initializer may refer to a variable declared
        // later in the component; without this, generating that initializer
        // reaches forVarRef's fresh-import path, which assumes the shape of an
        // immutable variable's field.
        for (Decl d : x.getDecls()) {
            if (d instanceof VarDecl) {
                this.addTopLevelVarBinding((VarDecl) d);
            }
        }

        EachDeclaration each = new EachDeclaration();
        List<Decl> prepared = new ArrayList<Decl>();
        for (Decl d : x.getDecls()) {
            boolean accepted = true;
            if (d instanceof ObjectDecl) {
                ObjectDecl od = (ObjectDecl) d;
                accepted = each.accepts(d, g -> new CodeGen(g, STypesUtil.analyzerInside(od.getHeader(), typeAnalyzer)).forObjectDeclPrePass(od));
            } else if (d instanceof VarDecl) {
                accepted = each.accepts(d, g -> g.forVarDeclPrePass((VarDecl)d));
            }
            if (accepted) prepared.add(d);
        }

        for ( Decl d : prepared ) {
            each.accepts(d, g -> d.accept(g));
        }

        // Each numeral coercion as one method of the four numbers.
        for (FnDecl d : numeralCoercionMethods(x)) {
            each.accepts(d, g -> d.accept(g));
        }

        // Each numeral's place that holds no JVM constant: its field and the
        // method that fills it, called from the static initializer below.
        for (NumeralCoercionSite site : new ArrayList<NumeralCoercionSite>(numeralCoercionSites)) {
            if (site.owner == null) each.accepts(site.whole, g -> g.emitNumeralSiteInitializer(site));
        }

        // The class of a component with a refused declaration is not finished.
        refusals.report();

        // Static initializer for this class, emitted after the declarations, whose
        // numeral places it fills (emitNumeralCoercionSites).
        // Since all top-level fields and singleton objects are singleton inner classes,
        // this does nothing for these.
        mv = cw.visitCGMethod(ACC_STATIC,
                "<clinit>",
                "()V",
                null,
                null);

        /*
         * Dynamic inference caching tables
         * 
         * Any top-level overloaded function that is generic (either from its own
         * definition or its defining trait in the case of functional methods)
         * may be dynamically instantiated.  
         * 
         * In the declaring component, we keep tables with instances of the
         * instantiated generic function to avoid always invoking the
         * classloader.  Because of variance, we cannot
         * necessarily make assumptions based on the static types, even
         * from instantiated traits/objects, which is why even tables for functional
         * methods are put at the Component level
         */
        
        // tables to cache dynamic instantiations of generic functions
        // of this component, and, for the arms of its calls' overload sets, of an api's
        // or of this component's where the name has no other declaration here
        Set<String> tables = new java.util.LinkedHashSet<String>();
        for (Functional def : tabledInWrittenOrder(this.topLevelOverloads))
            //table name built off the unambiguous name for the function definition (includes line numbers)
            tables.add(Naming.cacheTableName(def.unambiguousName().getText()));
        Set<String> callersTables = new java.util.TreeSet<String>();
        for (RewrittenSet named : rewrittenSets.values())
            for (OverloadSet.AmongApis os : named.sets.values())
                callersTables.addAll(os.callersTables());
        tables.addAll(callersTables);
        for (String tableName : tables) {
            
            //owning class is the component class
            String className = packageAndClassName;
            
            //A) declare static field
            //B) in static initializer:
            //   1) new table
            //   2) call constructor
            //   3) store into static field
            
            cw.visitField(ACC_PUBLIC + ACC_STATIC + ACC_FINAL,   //A)
                          tableName, 
                          Naming.CACHE_TABLE_DESC,
                          null, null);
            mv.visitTypeInsn(NEW, Naming.CACHE_TABLE_TYPE); //B.1)
            mv.visitInsn(DUP);
            mv.visitMethodInsn(INVOKESPECIAL, Naming.CACHE_TABLE_TYPE, "<init>", "()V"); //B.2)
            mv.visitFieldInsn(PUTSTATIC, className, tableName, Naming.CACHE_TABLE_DESC); //B.3)
        }
        
        // After the caching tables, which a coercion's body may read.
        emitNumeralCoercionSites();

        voidEpilogue();

        //        System.out.println("About to print parallelism table for " + packageAndClassName);
        //        pa.printTable();
        cw.dumpClass( packageAndClassName );
        
    }

    public void forDecl(Decl x) {
        throw sayWhat(x, "Can't handle decl class "+x.getClass().getName());
    }

    // ForDoParallel is just like forExprsParallel except we need to clear the stack
    // of those pesky FVoids for the arms of the DO.
    public void forDoParallel(List<? extends Expr> args, Type domain_type, List<VarCodeGen> vcgs) {
        boolean clearStackAtEnd = true;
        genParallelExprs(args, domain_type, vcgs, clearStackAtEnd);
    }

    public void forDo(Do x) {
        debug("forDo ", x);
        int n = x.getFronts().size();
        popAll(mv, 0);

        if (n > 1) {
            forDoParallel(x.getFronts(), NodeFactory.makeVoidType(x.getInfo().getSpan()), null);
        } else { 
            x.getFronts().get(0).accept(this);
        }
    }


//     public void forDo(Do x) {
//         // TODO: these ought to occur in parallel!
//         debug("forDo ", x);
//         int onStack = 0;
//         for ( Block b : x.getFronts() ) {
//             popAll(onStack);
//             b.accept(this);
//             onStack = 1;
//         }
//     }

    // TODO: arbitrary-precision version of FloatLiteralExpr, correct
    // handling of types other than double (float should probably just
    // truncate, but we want to warn if we lose bits I expect).
    public void forFloatLiteralExpr(FloatLiteralExpr x) {
        debug("forFloatLiteral ", x);
        BigInteger den = BigInteger.valueOf(x.getDenomBase()).pow(x.getDenomPower());
        BigInteger num = x.getIntPart().multiply(den).add(x.getNumerator());
        String typed = numeralTarget(x);
        // prefix minus on a numeral as written: the node holds the magnitude, so
        // that -0.0 is IEEE's negative zero
        boolean negated = com.sun.fortress.nodes_util.NumeralNumbers.kindOf(x.getText()) ==
                          com.sun.fortress.nodes_util.NumeralNumbers.Kind.NEGATED;
        if (typed.equals("RR32")) {
            mv.visitLdcInsn(Float.valueOf(negated ? -roundToFloat(num, den) : roundToFloat(num, den)));
            mv.visitMethodInsn(INVOKESTATIC, NamingCzar.internalFortressRR32, NamingCzar.make,
                               Naming.makeMethodDesc(NamingCzar.descFloat, NamingCzar.descFortressRR32));
            return;
        }
        double val = roundToDouble(num, den);
        if (negated) val = -val;
        if (typed.equals("RR64")) {
            mv.visitLdcInsn(Double.valueOf(val));
            mv.visitMethodInsn(INVOKESTATIC, NamingCzar.internalFortressRR64, NamingCzar.make,
                               Naming.makeMethodDesc(NamingCzar.descDouble, NamingCzar.descFortressRR64));
            return;
        }
        // No numeral value exists at run time: a numeral that no place typed
        // is its default, an RR64.
        mv.visitLdcInsn(Double.valueOf(val));
        mv.visitMethodInsn(INVOKESTATIC, NamingCzar.internalFortressRR64, NamingCzar.make,
                           Naming.makeMethodDesc(NamingCzar.descDouble, NamingCzar.descFortressRR64));
    }

    public void forThrow(Throw x) {
        debug("forThrow ", x);
        Expr e = x.getExpr();

        mv.visitTypeInsn(NEW, "com/sun/fortress/compiler/runtimeValues/FException");
        mv.visitInsn(DUP);
        e.accept(this);
        mv.visitMethodInsn(INVOKESPECIAL, "com/sun/fortress/compiler/runtimeValues/FException",
                           "<init>",
                           "(Lcom/sun/fortress/compiler/runtimeValues/FValue;)V");
        mv.visitInsn(ATHROW);
    }

    /*
     * try (Specification/basic/expressions/try.tex, section "Try Expressions").
     * The catch and forbid clauses take an FException that the try block
     * throws.  The finally clause runs after the try block and any catch or
     * forbid clause, on every way out of them: a normal completion, a catch
     * clause that completes either way, an exception that no clause takes and
     * is passed on, the ForbiddenException that a forbid clause throws, and an
     * exit (a LabelExit) that leaves them.  Its one copy runs after the label
     * that the normal ways reach; a handler of every Throwable over the block
     * and the clauses keeps the escaping one in a local, runs the finally
     * clause, and throws it on.
     */
    public void forTry(Try x) {
         Label l0 = new Label();
         Label l1 = new Label();
         Label l2 = new Label();
         Label normal = new Label(); // where the block and a taken catch clause complete normally

         Block body = x.getBody();
         Option<Catch> catchClauses = x.getCatchClause();
         List<BaseType> forbid = x.getForbidClause();
         Option<Block> finallyClause = x.getFinallyClause();
         boolean handles = catchClauses.isSome() || !forbid.isEmpty();

         // The expression's type, at which the block and each clause leave their value (forIf).
         Type joined = x.getInfo().getExprType().unwrap(null);

         mv.visitLabel(l0);
         body.accept(this);
         castToTypeBelow(body, joined);
         mv.visitLabel(l1);
         if (!handles && finallyClause.isNone()) return;
         mv.visitJumpInsn(GOTO, normal);

         if (handles) {
             // After the body's code, so that the entry of a try or an atomic block nested in the
             // body comes first in the exception table, where the JVM takes the first that covers a throw.
             mv.visitTryCatchBlock(l0,l1,l2, "com/sun/fortress/compiler/runtimeValues/FException");
             mv.visitLabel(l2);
             // We really should have desugared this into typecase, but for now...

             mv.visitFrame(Opcodes.F_SAME1, 0, null, 1, new Object[] {"com/sun/fortress/compiler/runtimeValues/FException"});

             if (catchClauses.isSome()) {
                 Catch _catch = catchClauses.unwrap();
                 Id name = _catch.getName();

                 List<CatchClause> clauses = _catch.getClauses();
                 for (CatchClause clause : clauses) {
                     Label end = new Label(); // if catch clause does not match, skip clause body
                     BaseType match = clause.getMatchType();

                     mv.visitInsn(DUP); // Save Java exception while we fiddle with Fortress data
                     mv.visitMethodInsn(INVOKEVIRTUAL, "com/sun/fortress/compiler/runtimeValues/FException",
                                        "getValue","()Lcom/sun/fortress/compiler/runtimeValues/FValue;");

                     InstantiatingClassloader.generalizedInstanceOf(mv, NamingCzar.jvmTypeDesc(match, thisApi(), Flatten.Role.CAST_TARGET));
                     mv.visitJumpInsn(IFEQ, end);
                     mv.visitMethodInsn(INVOKEVIRTUAL, "com/sun/fortress/compiler/runtimeValues/FException",
                                        "getValue","()Lcom/sun/fortress/compiler/runtimeValues/FValue;");
                     bindAndGenerateClauseBody(name, match, clause.getBody());
                     castToTypeBelow(clause.getBody(), joined);
                     mv.visitJumpInsn(GOTO, normal);
                     mv.visitLabel(end);
                 }
             }
             // An exception that no catch clause took, of a type that the forbid
             // clause lists, is thrown on as a ForbiddenException chained to it.
             for (BaseType forbidden : forbid) {
                 Label next = new Label(); // not of this type: try the next one
                 mv.visitInsn(DUP);
                 mv.visitMethodInsn(INVOKEVIRTUAL, "com/sun/fortress/compiler/runtimeValues/FException",
                                    "getValue","()Lcom/sun/fortress/compiler/runtimeValues/FValue;");
                 InstantiatingClassloader.generalizedInstanceOf(mv, NamingCzar.jvmTypeDesc(forbidden, thisApi(), Flatten.Role.CAST_TARGET));
                 mv.visitJumpInsn(IFEQ, next);
                 mv.visitMethodInsn(INVOKEVIRTUAL, "com/sun/fortress/compiler/runtimeValues/FException",
                                    "getValue","()Lcom/sun/fortress/compiler/runtimeValues/FValue;");
                 throwForbiddenException(x);
                 mv.visitLabel(next);
             }
             mv.visitInsn(ATHROW); // Rethrow if no match
         }

         if (finallyClause.isNone()) {
             mv.visitLabel(normal);
             return;
         }

         // The escaping ways out: the handler's entry is written after the clauses' code,
         // so that the entries of a try, a label or an atomic block nested in them come first.
         Label covered = new Label();
         Label escape = new Label();
         Label runFinally = new Label();
         Label completed = new Label();
         mv.visitLabel(covered);
         mv.visitTryCatchBlock(l0, covered, escape, null);

         mv.visitLabel(escape);
         int escaping = mv.createCompilerLocal("escaping", "Ljava/lang/Throwable;");
         mv.visitVarInsn(ASTORE, escaping);
         mv.visitInsn(ACONST_NULL); // in place of the provisional value, which the throw below discards
         mv.visitJumpInsn(GOTO, runFinally);

         mv.visitLabel(normal);
         mv.visitInsn(ACONST_NULL);
         mv.visitVarInsn(ASTORE, escaping);

         mv.visitLabel(runFinally);
         finallyClause.unwrap().accept(this);
         popAll(mv, 1);
         mv.visitVarInsn(ALOAD, escaping);
         mv.visitJumpInsn(IFNULL, completed);
         mv.visitVarInsn(ALOAD, escaping);
         mv.visitInsn(ATHROW);
         mv.visitLabel(completed);
         mv.disposeCompilerLocal(escaping);
    }

    /**
     * Expects a Fortress exception value on the stack, and throws a new
     * ForbiddenException whose chain is that value.  The constructor is the
     * library's, called as a call of it written in the source is; its api
     * names its own types without qualification.
     */
    private void throwForbiddenException(Try x) {
        Span span = NodeUtil.getSpan(x);
        String lib = WellKnownNames.fortressLibrary();
        APIName libApi = NodeFactory.makeAPIName(span, lib);
        Id ctorName = NodeFactory.makeId(span, WellKnownNames.forbiddenException);
        Relation<IdOrOpOrAnonymousName, Function> fns =
            NodeUtil.nameString(thisApi()).equals(lib) ? ci.functions()
            : env.api(libApi).functions();
        Set<Function> ctors = fns.matchFirst(ctorName);
        if (ctors.size() != 1 || ctors.iterator().next().getReturnType().isNone())
            throw sayWhat(x, "Forbid clause: no single " + WellKnownNames.forbiddenException + " in " + lib);
        Function ctor = ctors.iterator().next();
        Type chainType = NodeUtil.getParamType(ctor.parameters(), span);
        ArrowType arrow = NodeFactory.makeArrowType(span, chainType, ctor.getReturnType().unwrap());
        Pair<String, String> pkgClassAndMethod =
            idToPackageClassAndName(NodeFactory.makeId(span, lib, WellKnownNames.forbiddenException));

        InstantiatingClassloader.generalizedCastTo(mv, NamingCzar.jvmTypeDesc(chainType, libApi, Flatten.Role.CAST_TARGET));
        mv.visitMethodInsn(INVOKESTATIC, pkgClassAndMethod.first(), pkgClassAndMethod.second(),
                           NamingCzar.jvmTypeDesc(arrow, libApi, Flatten.Role.METHOD));
        // As forThrow throws a value: wrap it in an FException.
        mv.visitTypeInsn(NEW, "com/sun/fortress/compiler/runtimeValues/FException");
        mv.visitInsn(DUP_X1);
        mv.visitInsn(SWAP);
        mv.visitMethodInsn(INVOKESPECIAL, "com/sun/fortress/compiler/runtimeValues/FException",
                           "<init>",
                           "(Lcom/sun/fortress/compiler/runtimeValues/FValue;)V");
        mv.visitInsn(ATHROW);
    }

    private Type getType(TypeOrPattern t) {
        if (t instanceof Type) return (Type)t;
        else {
            Pattern p = (Pattern)t;
            if (p.getName().isSome()) return p.getName().unwrap();
            else {
                List<Type> types = new ArrayList<Type>();
                for (PatternBinding pb : p.getPatterns().getPatterns()) {
                    if (pb instanceof PlainPattern &&
                        ((PlainPattern)pb).getIdType().isSome()) {
                        types.add(getType(((PlainPattern)pb).getIdType().unwrap()));
                    } else if (pb instanceof TypePattern) {
                        types.add(((TypePattern)pb).getTyp());
                    } else 
                        //                        return error("typecase match failure!");
                        throw new RuntimeException("typcase match failure!");
                }
                return NodeFactory.makeTupleType(types);
            }
        }
    }

    // May be useful for debugging expr types.  chf
    private void printExprAndClassInfo(Expr expr) {
        mv.visitFieldInsn(GETSTATIC, "java/lang/System", "out", "Ljava/io/PrintStream;");
        mv.visitTypeInsn(NEW, "java/lang/StringBuilder");
        mv.visitInsn(DUP);
        mv.visitMethodInsn(INVOKESPECIAL, "java/lang/StringBuilder", "<init>", "()V");
        mv.visitLdcInsn("Object = ");
        mv.visitMethodInsn(INVOKEVIRTUAL, "java/lang/StringBuilder", "append", "(Ljava/lang/String;)Ljava/lang/StringBuilder;");
        expr.accept(this);
        mv.visitMethodInsn(INVOKEVIRTUAL, "java/lang/StringBuilder", "append", "(Ljava/lang/Object;)Ljava/lang/StringBuilder;");
        mv.visitLdcInsn(" of class ");
        mv.visitMethodInsn(INVOKEVIRTUAL, "java/lang/StringBuilder", "append", "(Ljava/lang/String;)Ljava/lang/StringBuilder;");
        expr.accept(this);
        mv.visitMethodInsn(INVOKEVIRTUAL, "java/lang/Object", "getClass", "()Ljava/lang/Class;");
        mv.visitMethodInsn(INVOKEVIRTUAL, "java/lang/StringBuilder", "append", "(Ljava/lang/Object;)Ljava/lang/StringBuilder;");
        mv.visitMethodInsn(INVOKEVIRTUAL, "java/lang/StringBuilder", "toString", "()Ljava/lang/String;");
        mv.visitMethodInsn(INVOKEVIRTUAL, "java/io/PrintStream", "println", "(Ljava/lang/String;)V");
    }

    public void forTypecase(Typecase x) {
        Expr expr = x.getBindExpr();
        Type selector = exprType(expr);
        expr.accept(this);
        
        Label done = new Label();
        for (TypecaseClause c : x.getClauses()) {
            Label next = new Label();
            Label end = new Label();
            TypeOrPattern match = c.getMatchType();
            Type typ = getType(match);
            mv.visitInsn(DUP);
            InstantiatingClassloader.generalizedInstanceOf(mv, NamingCzar.jvmTypeDesc(typ, thisApi(), Flatten.Role.CAST_TARGET));
            mv.visitJumpInsn(IFNE, next);
            mv.visitJumpInsn(GOTO, end);
            mv.visitLabel(next);
            if (c.getName().isSome()) {
                bindAndGenerateClauseBody(c.getName().unwrap(), clauseNameType(typ, selector), c.getBody());
            } else if (namesTupleElements(match)) {
                bindElementsAndGenerateClauseBody((Pattern) match, (TupleType) clauseNameType(typ, selector), c.getBody());
            } else {
                mv.visitInsn(POP);
                c.getBody().accept(this);
            }
            mv.visitJumpInsn(GOTO, done);
            mv.visitLabel(end);
         }

        if (x.getElseClause().isSome()) {
            mv.visitInsn(POP);
        	x.getElseClause().unwrap().accept(this);
            mv.visitJumpInsn(GOTO, done);
        }

         mv.visitMethodInsn(INVOKESTATIC,
                            NamingCzar.internalFortressVoid, NamingCzar.make,
                            NamingCzar.voidToFortressVoid);

         mv.visitLabel(done);


    }

    /* The type at which a typecase clause's name is stored, for a clause of type clause over
     * a selector of type selector: the selector's, where the clause's lies above it, else the
     * clause's.  The checker gives the name the intersection of the two (typecase.tex, section
     * "Typecase Expressions"), and where neither lies above the other, castToTypeBelow casts
     * the name at a use that needs the selector's.  A tuple's, element by element. */
    private Type clauseNameType(Type clause, Type selector) {
        if (selector instanceof TraitSelfType) selector = ((TraitSelfType) selector).getNamed();
        if (clause instanceof TupleType && selector instanceof TupleType) {
            TupleType ct = (TupleType) clause, st = (TupleType) selector;
            int n = ct.getElements().size();
            if (n < 2 || n != st.getElements().size() || ct.getVarargs().isSome() || st.getVarargs().isSome())
                return clause;
            List<Type> elements = new ArrayList<Type>(n);
            for (int i = 0; i < n; i++)
                elements.add(clauseNameType(ct.getElements().get(i), st.getElements().get(i)));
            return NodeFactory.makeTupleType(NodeUtil.getSpan(ct), elements);
        }
        if (!(selector instanceof VarType || selector instanceof TraitType) || namesOpenedSize(selector))
            return clause;
        return typeAnalyzer.lteq(selector, clause) ? selector : clause;
    }

    private void bindAndGenerateClauseBody(Id name, Type typ, Block body) {
        InstantiatingClassloader.generalizedCastTo(mv, NamingCzar.jvmTypeDesc(typ, thisApi(), Flatten.Role.CAST_TARGET));
        CodeGen cg = new CodeGen(this);
        VarCodeGen vcg = new VarCodeGen.LocalVar(name, typ, cg);
        cg.addLocalVar(vcg);
        vcg.assignValue(mv);
        body.accept(cg);
        vcg.outOfScope(mv);
    }

    /* Whether a clause's tuple pattern, as (a': A, b': B), names one of its elements, or a name
     * inside the nested tuple pattern of an element, as s in (ZZ32, q: (s: String, ZZ32)). */
    private static boolean namesTupleElements(TypeOrPattern match) {
        if (!(match instanceof Pattern) || ((Pattern) match).getName().isSome()) return false;
        for (PatternBinding pb : ((Pattern) match).getPatterns().getPatterns())
            if (pb instanceof PlainPattern &&
                (!NodeUtil.isUnderscore(((PlainPattern) pb).getName()) || namesNestedElements((PlainPattern) pb)))
                return true;
        return false;
    }

    /* Whether an element's pattern binding has a nested tuple pattern that names an element. */
    private static boolean namesNestedElements(PlainPattern pb) {
        return pb.getIdType().isSome() && namesTupleElements(pb.getIdType().unwrap());
    }

    /* Each name of the clause's tuple pattern is bound to its element of the matched tuple, at the pattern's type for it. */
    private void bindElementsAndGenerateClauseBody(Pattern p, TupleType typ, Block body) {
        CodeGen cg = new CodeGen(this);
        List<VarCodeGen> vcgs = new ArrayList<VarCodeGen>();
        bindElements(p, typ, cg, vcgs);
        body.accept(cg);
        for (int i = vcgs.size() - 1; i >= 0; i--) vcgs.get(i).outOfScope(mv);
    }

    /* Binds each name of the tuple pattern p to its element of the tuple on the stack, at the
     * pattern's type for it, and each name inside the nested tuple pattern of an element to its
     * element of that element, as the pattern's own names are bound; pops the tuple. */
    private void bindElements(Pattern p, TupleType typ, CodeGen cg, List<VarCodeGen> vcgs) {
        String tuple_type = NamingCzar.jvmTypeDesc(typ, thisApi(), Flatten.Role.CAST_TARGET);
        String[] element_descs = NamingCzar.makeTupleElementDescriptors(typ, thisApi());
        List<PatternBinding> bindings = p.getPatterns().getPatterns();
        InstantiatingClassloader.generalizedCastTo(mv, tuple_type);
        for (int i = 0; i < bindings.size(); i++) {
            PatternBinding pb = bindings.get(i);
            if (!(pb instanceof PlainPattern)) continue;
            PlainPattern pp = (PlainPattern) pb;
            boolean named = !NodeUtil.isUnderscore(pp.getName());
            boolean nested = namesNestedElements(pp);
            if (!named && !nested) continue;
            mv.visitInsn(DUP);
            mv.visitMethodInsn(INVOKEINTERFACE, tuple_type,
                               InstantiatingClassloader.TUPLE_TYPED_ELT_PFX + (Naming.TUPLE_ORIGIN + i),
                               "()" + Naming.internalToDesc(element_descs[i]));
            if (nested) {
                if (named) mv.visitInsn(DUP);
                bindElements((Pattern) pp.getIdType().unwrap(), (TupleType) typ.getElements().get(i), cg, vcgs);
            }
            if (named) {
                VarCodeGen vcg = new VarCodeGen.LocalVar(pp.getName(), typ.getElements().get(i), cg);
                cg.addLocalVar(vcg);
                vcg.assignValue(mv);
                vcgs.add(vcg);
            }
        }
        mv.visitInsn(POP);
    }


    /**
     * Generate the closure class for a generic function.  Also used to create
     * a closure implementing a generic method (in which case a downcast is
     * required in the closure's apply method).
     * 
     * 
     * @param x
     * @param name
     * @param selfIndex
     * @param savedInATrait 
     * @param forceCastParam0InApply
     */
    public String generateGenericFunctionClass(FnNameInfo x, GenericMethodBodyMaker body_maker, IdOrOp name,
                                            int selfIndex, String forceCastParam0InApply) {
        /*
         * Different plan for static parameter decls;
         * instead of a method name, we are looking for an
         * inner class name, similar to how these are constructed
         * for traits.
         *
         * The inner class name has the form
         *
         * PKG.componentGEAR$function[\t1;t2;n3;o4\]ENVELOPEarrow[\d1;d2;r\]
         *
         * where
         * PKG is package name
         * component is component name
         * GEAR is Unicode "GEAR"
         * function is function name
         * t1, t2, n3, o4 encode static parameter kinds
         * ENVELOPE is unicode Envelope (just like a closure)
         * arrow is "Arrow", the stem on a generic arrow type
         * d1, d2, r are the type parameters of the arrow type.
         *
         * These classes will have all the attributes required of a
         * closure class, except that the static parameters will be
         * dummies to be replaced at instantiation time.
         */

        /*
         * Need to modify the
         * signature, depending on
         * circumstances.
         */


        List<StaticParam> static_params = x.static_params;
        
        String sig =
            NamingCzar.jvmSignatureFor(x.functionArrowType(), component.getName());

        /* TODO Really, the canonicalization of the type names should occur
         * in static analysis.  This has to use names that will be known
         * at the reference site, so for now we are using the declared
         * names.  In rare cases, this might lead to a problem.
         */
        // String generic_arrow_type = NamingCzar.jvmTypeDesc(fndeclToType(x), thisApi(), false);

        // TODO different collision rules for top-level and for
        // methods. (choice of mname)

        if (selfIndex != Naming.NO_SELF) {
            sig = Naming.removeNthSigParameter(sig, selfIndex);
        } 
        
        // TODO refactor, this is computed in another place.
        
        /* 
         * This may be a mistake, but class name and the file name do not match.
         * The reason for this is that the class is not really a class; it is 
         * a template to be filled in.  The class name needs parameter slots
         * embedded in it so that they can be replaced at instantiation time,
         * but it is more convenient (but perhaps not 100% necessary at this
         * point, given the use of metadata) to omit the parameters from the
         * container's file name.
         */
//        String PCN_for_class =
//            Naming.genericFunctionPkgClass(packageAndClassName, mname,
//                                               sparams_part, generic_arrow_type);
//        
//        String PCN_for_file =
//            Naming.genericFunctionPkgClass(packageAndClassName, mname,
//                        Naming.makeTemplateSParams(sparams_part) , generic_arrow_type);
        PCNforClosure pair = nonCollidingClosureName(x, selfIndex, name,
                static_params, this.packageAndClassName);
        
        String PCN_for_class = pair.PCN;
        String PCN_for_file = pair.PCNOuter;
        Naming.XlationData xldata = pair.xldata;

        // System.err.println(PCN);

        CodeGen cg = new CodeGen(this);
        cg.cw = new CodeGenClassWriter(ClassWriter.COMPUTE_FRAMES, cw);

        ArrayList<InitializedStaticField> isf_list = new ArrayList<InitializedStaticField>();

        // This creates the closure bits
        String applied_method = InstantiatingClassloader.closureClassPrefix(PCN_for_class, cg.cw, PCN_for_class, sig, forceCastParam0InApply, isf_list);

        // Code below cribbed from top-level/functional/ordinary method

        String modified_sig = sig;
        if (forceCastParam0InApply != null) {
            modified_sig = Naming.replaceNthSigParameter(sig, 0, Naming.internalToDesc(forceCastParam0InApply));
            // Ought to rewrite params for better debugging info, but yuck, it is hard.
        }

        body_maker.generateGenericMethodBody(cg, selfIndex, applied_method,
                modified_sig);

        InstantiatingClassloader.optionalStaticsAndClassInitForTO(isf_list, cg.cw);

        cg.cw.dumpClass(PCN_for_file, xldata);
        
        //used when we need to infer static parameters at runtime
//        CodeGen cg2 = new CodeGen(this);
//        cg2.generateRuntimeInstantiationClass(PCN_for_file, header.getStaticParams().size());
        
        return PCN_for_file;
    }

    public abstract static class GenericMethodBodyMaker {
        public abstract void generateGenericMethodBody(CodeGen cg, int selfIndex,
                String applied_method, String modified_sig);
    }
    
    static class GenericMethodBodyMakerFnDecl extends GenericMethodBodyMaker {
        FnDecl fndecl;
        /* The type of the first parameter, self, in the body, or null for its declared type. */
        Type selfType;
        /* The static parameters that the body adds to those in scope around it, or null for all of the declaration's. */
        List<StaticParam> ownParams;
        GenericMethodBodyMakerFnDecl(FnDecl fndecl) {
            this(fndecl, null, null);
        }

        /*
         * A generic method's body, whose class's apply casts its first argument, self, to the
         * class of the trait or object that declares the method (generateGenericFunctionClass,
         * forceCastParam0InApply): the body takes self at selfType, that declaring type, as
         * addSelf gives it to a method without static parameters, and not at the static type
         * of self at the call, so that a closure that captures self holds it at that type.
         * The declaration lists the type's static parameters beside its own, ownParams (convertGenericMethodToClosureDecl),
         * but the type's are in scope already, with the bounds that its clauses give them.
         */
        GenericMethodBodyMakerFnDecl(FnDecl fndecl, Type selfType, List<StaticParam> ownParams) {
            super();
            this.fndecl = fndecl;
            this.selfType = selfType;
            this.ownParams = ownParams;
        }
        
        public void generateGenericMethodBody(CodeGen cg, int selfIndex,
                String applied_method, String modified_sig) {
            Expr body = fndecl.getBody().unwrap();
            FnHeader header = fndecl.getHeader();
            List<Param> params = header.getParams();
            if (selfType != null) {
                params = new ArrayList<Param>(params);
                params.set(0, NodeFactory.makeParam(params.get(0).getName(), selfType));
            }
            int modifiers = ACC_PUBLIC | ACC_STATIC ;
            /* The body's types name the declaration's static parameters and where-clause variables;
               the bounds are those that the checker read it with, also a lifted coercion's. */
            CodeGen bcg = new CodeGen(cg, ownParams == null ? STypesUtil.analyzerInside(fndecl, cg.typeAnalyzer)
                                          : cg.typeAnalyzer.extendJ(ownParams, header.getWhereClause()));
            bcg.generateActualMethodCode(modifiers, applied_method, modified_sig, params, selfIndex,
                                         selfIndex != Naming.NO_SELF, body,
                                         header.getReturnType().unwrap(null));
        }
     }
    
  
//    private void generateRuntimeInstantiationClass(String templateClassName, int numStaticParams) {
//        String tableClassName = templateClassName.substring(0, templateClassName.indexOf(Naming.LEFT_OXFORD)) + "$TABLE";
//        //tableClassName = tableClassName.replace(Naming.GEAR, "");
//        
//        cw = new CodeGenClassWriter(ClassWriter.COMPUTE_FRAMES, cw);
//        // Begin with a class
//        cw.visit(InstantiatingClassloader.JVM_BYTECODE_VERSION, ACC_PUBLIC, tableClassName, null, NamingCzar.internalObject, null);
//        
//        int modifiers = ACC_PUBLIC | ACC_STATIC ;
//        String sig = InstantiatingClassloader.jvmSignatureForNTypes(numStaticParams, 
//                                                                    Naming.RTTI_CONTAINER_TYPE, 
//                                                                    Naming.internalToDesc(NamingCzar.internalObject));
//        mv = cw.visitCGMethod(modifiers, "getFunctionBody", sig, null, null);
//        mv.visitCode();
//        mv.visitLdcInsn(templateClassName);
//        for (int i = 0; i < numStaticParams; i++) {
//            mv.visitVarInsn(ALOAD, i);
//        }
//        
//        String ic_sig = InstantiatingClassloader.jvmSignatureForOnePlusNTypes(NamingCzar.internalString, numStaticParams, 
//                Naming.RTTI_CONTAINER_TYPE, 
//                Naming.internalToDesc(NamingCzar.internalObject));
//        mv.visitMethodInsn(INVOKESTATIC, "com/sun/fortress/runtimeSystem/InstantiatingClassloader", "loadClosureClass", ic_sig);
//        
//        mv.visitInsn(ARETURN);
//        mv.visitMaxs(Naming.ignoredMaxsParameter, Naming.ignoredMaxsParameter);
//        mv.visitEnd();
//        
//        cw.dumpClass(tableClassName);
//    }
    
    /**
     * Generate a generic method with a body.
     * 
     * Two methods must be generated.
     * 
     * One method is an instance method, like
     * a forwarding method, that takes a precomputed hashcode and a String
     * encoding the static parameters of the generic method (as they were
     * inferred or provided).  It returns a closure (one that has no particularly
     * interesting environment, really just a function pointer) made by specializing
     * the second method.  Obviously, these are cached.
     * 
     * The static parameters are slightly modified to include an encoding of
     * the static type of "self" at the call site; this is necessary to get
     * the type right on the returned arrow type, which makes "self" explicit.
     * 
     * The second method is a static method as if for a generic function, with
     * the signature of the original method, except that self is explicitly
     * prepended.  This is very similar to a trait default method, except that
     * it is generic.
     * 
     * @param x
     * @param name
     * @param selfIndex
     * @param savedInATrait 
     * @param returnType
     * @param inAMethod
     * @param body
     */
    private void generateGenericMethod(FnDecl x, IdOrOp name,
            int self_index,
            boolean savedInATrait,
            boolean inAMethod) {

        /*
         * First, create a modified FnDecl that looks like a top-level generic
         * method.
         * 
         * Add a new static parameter onto the front of the SP list; that will
         * be the call-site type of "self".
         * 
         * Next remove any explicit self parameter from within the parameter
         * list, and create a new explicit self parameter, with type given by
         * the new SP, and put that at the front of the parameter list (this
         * may require a minor bit of type-replumbing for self, not clear how
         * that works yet).
         * 
         */
        
        Span sp_span = x.getInfo().getSpan();
        
        FnDecl new_fndecl = convertGenericMethodToClosureDecl(x, self_index, sp_span);
        
                
        // This is not right yet -- the name is wrong.
        String TO_method_name = currentTraitObjectDecl.getHeader().getName().stringName() + Naming.UP_INDEX + name.getText();
        
        List<StaticParam> trait_static_parameters = currentTraitObjectDecl.getHeader().getStaticParams();
        
        String selfType = savedInATrait ? traitOrObjectName +  NamingCzar.springBoard : traitOrObjectName;
        // Bug here, not getting the type name right.
        Id gfid = NodeFactory.makeId(sp_span, TO_method_name);
        // The parameter of the call-site type of self, then the method's own.
        List<StaticParam> own_static_parameters = new InsertedList<StaticParam>(
            x.getHeader().getStaticParams(), 0, new_fndecl.getHeader().getStaticParams().get(0));
        String template_class_name = 
            generateGenericFunctionClass(new FnNameInfo(new_fndecl, trait_static_parameters, thisApi()),
                    new GenericMethodBodyMakerFnDecl(new_fndecl,
                            STypesUtil.declToTraitType(currentTraitObjectDecl), own_static_parameters), gfid,
                    Naming.NO_SELF, traitOrObjectName);
        
        String method_name = NamingCzar.genericMethodName(new FnNameInfo(x, trait_static_parameters, thisApi()), self_index, thisApi());
        boolean overloaded = typeLevelOverloadedNamesAndSigs.takes(method_name);
        String table_name = NamingCzar.ownName(Naming.cacheTableName(method_name), overloaded);  //closure table uses the unmangled method name
        method_name = NamingCzar.ownName(method_name, overloaded);
        generateGenericMethodClosureFinder(method_name, table_name, template_class_name, selfType, savedInATrait);
        
        
    }

    /**
     * Creates a new FnDecl for the generic closure created to implement a generic method.
     * 
     * @param x
     * @param self_index
     * @param sp_span
     * @return
     */
    public FnDecl convertGenericMethodToClosureDecl(FnDecl x, int self_index,
            Span sp_span) {
        FnHeader xh = x.getHeader();
        List<StaticParam> sparams = xh.getStaticParams();
        List<Param> params = xh.getParams();
        Type returnType = xh.getReturnType().unwrap();
        Id sp_name = NodeFactory.makeId(sp_span, Naming.UP_INDEX);
        Id p_name = NamingCzar.selfName(sp_span);
        StaticParam new_sp = NodeFactory.makeTypeParam(sp_span, Naming.UP_INDEX);
        
        // also splice in trait/object sparams, if any.
        List<StaticParam> new_sparams = new ConcatenatedList<StaticParam>(
                new InsertedList<StaticParam>(sparams, 0, new_sp),
                this.currentTraitObjectDecl.getHeader().getStaticParams());
        
        Param new_param = NodeFactory.makeParam(p_name, NodeFactory.makeVarType(sp_span, sp_name));
        List<Param> new_params = new InsertedList<Param>(
                (self_index != Naming.NO_SELF ? new DeletedList<Param>(params, self_index) : params),
                0, new_param);
        Option<Expr> body = x.getBody();
        
        FnDecl new_fndecl = NodeFactory.makeFnDecl(sp_span, xh.getMods(), xh.getName(),
                new_sparams, new_params, xh.getReturnType(), xh.getThrowsClause(),
                xh.getWhereClause(), xh.getContract(), x.getUnambiguousName(), body, x.getImplementsUnambiguousName());
        return new_fndecl;
    }
    
    private static BAlongTree sampleLookupTable = new BAlongTree();


    // generateForwardingFor
    private String genericMethodName(Functional x, int selfIndex) {
        return NamingCzar.genericMethodName(new FnNameInfo(x, thisApi()), selfIndex, thisApi());    

//        IdOrOp name = x.name();
//        ArrowType at = fndeclToType(x, selfIndex);
//        String possiblyDottedName = Naming.fmDottedName(singleName(name), selfIndex);
//        
//        return genericMethodName(possiblyDottedName, at);
    }

    /*
     * The name of the finder that a dotted call of a generic method calls: the name that
     * generateGenericMethod gives the finder of the method's declaration, from the declaring
     * trait's own static parameters, as every class that answers the call holds it.  The
     * checker's overloading schema, from which the call's name schemaName is made, writes the
     * declaration's types at the receiver's instance of the declaring trait where the receiver
     * is a trait's self, as H for E where Twice[\H\] extends Gen[\H\] calls Gen[\E\]'s
     * mp[\G\], or T and 0 for T and b0 where Vector[\T,s0\] calls Array1[\T,b0,s0\]'s ivmap,
     * with the method's own static parameters at their bounds.  The declaration whose own
     * name, or whose types at the receiver's instance, give schemaName names the finder;
     * where none does, schemaName stands.
     */
    private String genericMethodFinderName(Type receiverType, IdOrOp method, int sargCount,
                                           String schemaName) {
        if (receiverType instanceof TraitSelfType)
            receiverType = ((TraitSelfType) receiverType).getNamed();
        if (!(receiverType instanceof TraitType)) return schemaName;
        /* The declarations by place, so that where two give schemaName, as a declaration and
         * the receiver's own declaration again at the instance, one compile names the same
         * finder as another: allMethods holds them in a set that iterates in the order of the
         * Functionals' identity hashes (R-996).  The receiver's class has both finders. */
        for (scala.Tuple3<Functional, StaticTypeReplacer, TraitType>
                 decl : byPlace(STypesUtil.allMethods((TraitType) receiverType, typeAnalyzer).secondSet())) {
            Functional f = decl._1();
            if (!(f instanceof HasSelfType) || f.staticParameters().size() != sargCount ||
                !f.name().getText().equals(method.getText()))
                continue;
            int self_index = ((HasSelfType) f).selfPosition();
            String declared = genericMethodName(f, self_index);
            if (declared.equals(schemaName)) return declared;
            ArrowType atInstance =
                (ArrowType) decl._2().replaceIn(FnNameInfo.fndeclToType(f, self_index));
            ArrowType schema = new FnNameInfo(f.staticParameters(), Collections.<StaticParam>emptyList(),
                    atInstance.getRange(), atInstance.getDomain(), thisApi(), method, f.getSpan())
                .normalizedSchema(atInstance);
            if (NamingCzar.genericMethodName(method, schema, thisApi()).equals(schemaName)) return declared;
        }
        return schemaName;
    }


    
    /**
     * @param name
     * @param sparams
     */
    public String genericMethodClosureName(FnNameInfo x, int selfIndex) {
        ArrowType at = x.methodArrowType(selfIndex);
        String possiblyDottedName = Naming.fmDottedName(singleName(x.getName()), selfIndex);
        
        return genericMethodClosureName(possiblyDottedName, at);    
    }
    
    private String genericMethodClosureName(Functional x, int selfIndex) {
        return genericMethodClosureName(new FnNameInfo(x, thisApi()), selfIndex);
    }
    
    // DRC-WIP

    private String genericMethodClosureName(IdOrOp name, ArrowType at) {
        return genericMethodClosureName(name.getText(), at);
    }

    private String genericMethodClosureName(String name, ArrowType at) {
        String generic_arrow_type = NamingCzar.jvmTypeDesc(at, thisApi(), Flatten.Role.CLASS);
        
        return genericMethodClosureName(name, generic_arrow_type);
    }

    private String genericMethodClosureName(String name, String generic_arrow_type) {
        /* Just append the schema.
         * TEMP FIX -- do sep w/HEAVY_X.
         * Need to stop substitution on static parameters from the method itself.
         * 
           Do not separate with HEAVY_X, because schema may depend on 
           parameters from parent trait/object.
           (HEAVY_X stops substitution in instantiator).
           */
        return name + Naming.UP_INDEX + Naming.HEAVY_CROSS + generic_arrow_type;
    }
    
    private final static String genericMethodClosureFinderSig = "(JLjava/lang/String;)Ljava/lang/Object;";
    
    /**
     * Generates the method that is called to find the closure for a generic method.
     * The method name is some minor frob on the Fortress method name, but it needs
     * the schema to help avoid overloading conflicts on the name.
     * 
     *  <pre>
     *  private static BAlongTree sampleLookupTable = new BAlongTree();
     *  public Object sampleLookup(long hashcode, String signature) {
     *  Object o = RTHelpers.cachedGenericMethodClosure(sampleLookupTable, hashcode, signature);
     *  if (o == null) 
     *     o = findGenericMethodClosure(hashcode,
     *                                  sampleLookupTable,
     *                                  "template_class_name",
     *                                  signature);
     *  return o;
     *  }
     *  </pre>
     * @param method_name - may be mangled to avoid a name clash
     * @param table_name - always the unmangled version of the method_name
     * @param template_class_name
     * @param savedInATrait 
     */
    public void generateGenericMethodClosureFinder(String method_name, final String table_name, String template_class_name, final String class_file, boolean savedInATrait) {
        
        initializedStaticFields_TO.add(new InitializedStaticField() {

            @Override
            public void forClinit(MethodVisitor my_mv) {
                my_mv.visitTypeInsn(NEW, Naming.CACHE_TABLE_TYPE);
                my_mv.visitInsn(DUP);
                my_mv.visitMethodInsn(INVOKESPECIAL, Naming.CACHE_TABLE_TYPE, "<init>", "()V");
                my_mv.visitFieldInsn(PUTSTATIC, class_file, table_name, Naming.internalToDesc(Naming.CACHE_TABLE_TYPE));
            }

            @Override
            public String asmName() {
                return table_name;
            }

            @Override
            public String asmSignature() {
                return Naming.internalToDesc(Naming.CACHE_TABLE_TYPE);
            }
            
        });
        
        int hashOff = savedInATrait ? 0 : 1;
        int stringOff = hashOff + 2;
        int tmpOff = stringOff + 1;
        
        int access = savedInATrait ? ACC_PUBLIC + ACC_STATIC : ACC_PUBLIC;
        if (savedInATrait)
            method_name = method_name + Naming.GENERIC_METHOD_FINDER_SUFFIX_IN_TRAIT;
        
        List<StaticParam> to_sparams = this.currentTraitObjectDecl.getHeader().getStaticParams();
        
        CodeGenMethodVisitor mv = cw.visitCGMethod(access, method_name, genericMethodClosureFinderSig, null, null);
        mv.visitCode();
        Label l0 = new Label();
        mv.visitLabel(l0);
        //mv.visitLineNumber(1331, l0);
        mv.visitFieldInsn(GETSTATIC, class_file, table_name, Naming.internalToDesc(Naming.CACHE_TABLE_TYPE));
        mv.visitVarInsn(LLOAD, hashOff);
        mv.visitVarInsn(ALOAD, stringOff);
        mv.visitMethodInsn(INVOKESTATIC, Naming.RT_HELPERS, "cachedGenericMethodClosure",
                "(" + Naming.CACHE_TABLE_DESC + "JLjava/lang/String;)Ljava/lang/Object;");
        mv.visitVarInsn(ASTORE, tmpOff);
        Label l1 = new Label();
        mv.visitLabel(l1);
        //mv.visitLineNumber(1332, l1);
        mv.visitVarInsn(ALOAD, tmpOff);
        Label l2 = new Label();
        mv.visitJumpInsn(IFNONNULL, l2);
        Label l3 = new Label();
        mv.visitLabel(l3);
        //mv.visitLineNumber(1333, l3);
        mv.visitVarInsn(LLOAD, hashOff);
        mv.visitFieldInsn(GETSTATIC, class_file, table_name,Naming.internalToDesc(Naming.CACHE_TABLE_TYPE));
        mv.visitLdcInsn(template_class_name);
        mv.visitVarInsn(ALOAD, stringOff);
        // if in a generic trait/object, need to call different method and include one more parameter.
        if (to_sparams.size() == 0) {
            mv.visitMethodInsn(INVOKESTATIC, Naming.RT_HELPERS, "findGenericMethodClosure", "(JLcom/sun/fortress/runtimeSystem/BAlongTree;Ljava/lang/String;Ljava/lang/String;)Ljava/lang/Object;");
        } else {
            // Need to use the substitute-at-load string operation.
            String string_sargs = NamingCzar.genericDecoration(null, to_sparams, null, thisApi());
            String loadString = Naming.opForString(Naming.stringMethod, string_sargs);
            mv.visitMethodInsn(INVOKESTATIC, Naming.magicInterpClass, loadString, "()Ljava/lang/String;");
            mv.visitMethodInsn(INVOKESTATIC, Naming.RT_HELPERS, "findGenericMethodClosure", "(JLcom/sun/fortress/runtimeSystem/BAlongTree;Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;)Ljava/lang/Object;");
        }
        mv.visitVarInsn(ASTORE, tmpOff);
        mv.visitLabel(l2);
        //mv.visitLineNumber(1335, l2);
        mv.visitFrame(F_APPEND,1, new Object[] {"java/lang/Object"}, 0, null);
        mv.visitVarInsn(ALOAD, tmpOff);
        mv.visitInsn(ARETURN);
        Label l4 = new Label();
        mv.visitLabel(l4);
        
        if (!savedInATrait)
            mv.visitLocalVariable("this", Naming.internalToDesc(class_file), null, l0, l4, 0);
        
        mv.visitLocalVariable("hashcode", "J", null, l0, l4, hashOff);
        mv.visitLocalVariable("signature", "Ljava/lang/String;", null, l0, l4, stringOff);
        mv.visitLocalVariable("o", "Ljava/lang/Object;", null, l1, l4, tmpOff);
        // 6,6 if in a generic trait.
        //        mv.visitMaxs(5, 5);
        mv.visitMaxs(Naming.ignoredMaxsParameter, Naming.ignoredMaxsParameter);            
        mv.visitEnd();  
    }

    private void generateTraitDefaultMethod(FnDecl x, IdOrOp name,
                                            List<Param> params,
                                            int selfIndex,
                                            Type returnType,
                                            Expr body) {
        int modifiers = ACC_PUBLIC | ACC_STATIC;

        Type traitType = STypesUtil.declToTraitType(currentTraitObjectDecl);

        /* Signature includes explicit leading self
           First version of sig includes duplicate self for
           functional methods, which is then cut out.
        */
        String sig = NamingCzar.jvmSignatureFor(
                         NodeUtil.getParamType(x),
                         NamingCzar.jvmTypeDesc(returnType, component.getName(), Flatten.Role.RESULT),
                         0,
                         traitType,
                         component.getName());

        // TODO different collision rules for top-level and for
        // methods.
        String mname;
        int n = params.size();
        if (selfIndex != Naming.NO_SELF) {
            sig = Naming.removeNthSigParameter(sig, selfIndex+1);
            mname = Naming.fmDottedName(singleName(name), selfIndex);
        } else {
            mname = singleName(name); // static params?
            n++;
        }

        
        
        CodeGen cg = whereClauseBodyCodeGen(x);
/*
 * Don't forward in the default methods after all -- do all duplication
 * in the inherited trait default class spine and in the object.
 */
        cg.generateActualMethodCode(modifiers, mname, sig, params, selfIndex,
                                    true, body, returnType);

        /*
         * Next emit an abstract redirecter, this makes life better
         * for our primitive type story.
         */

        // Dotted method; downcast self and
        // forward to static method in springboard class
        // with explicit self parameter.

        // InstantiatingClassloader.forwardingMethod(cw, mname, ACC_PUBLIC, 0,
        //                                           springBoardClass, mname, INVOKESTATIC,
        //                                           sig, n, true);
    }

    private void generateFunctionalBody(FnDecl x, IdOrOp name,
                                        List<Param> params,
                                        int selfIndex,
                                        Type returnType,
                                        boolean inAMethod,
                                        boolean savedInAnObject,
                                        Expr body) {
        /* options here:
         *  - functional method in object
         *  - normal method in object
         *  - top level
         */
        int modifiers = ACC_PUBLIC;

        /*
         * Need to modify the
         * signature, depending on
         * circumstances.
         */
        String sig = NamingCzar.jvmSignatureFor(NodeUtil.getParamType(x),
                                                returnType, component.getName());

        String mname;
        
        // TODO different collision rules for top-level and for
        // methods. (choice of mname)

        if (selfIndex != Naming.NO_SELF) {
            sig = Naming.removeNthSigParameter(sig, selfIndex);
            mname = Naming.fmDottedName(singleName(name), selfIndex);
        } else if (inAMethod ) { // savedInAnObject) {
            mname = singleName(name);
        } else {
            mname = nonCollidingSingleName(name, sig); 
        }

        CodeGen cg = whereClauseBodyCodeGen(x);
        
        if (savedInAnObject) {
            /* An object's method body takes its own name always: its plain name is the
               type's dispatch method where one takes it, else a forwarder to the body. */
            String mangled_mname = NamingCzar.ownName(mname, true);

            
            if (! typeLevelOverloadedNamesAndSigs.takes(NamingCzar.OverloadNames.method(mname, sig))) {
            /* The forwarder passes on each JVM parameter of sig: a method whose one
             * parameter is a tuple takes its elements, one JVM parameter each. */
            int jvm_params = new SignatureParser(sig).getJVMArguments().size();
            InstantiatingClassloader.forwardingMethod(cg.cw, mname, ACC_PUBLIC, 0,
                    traitOrObjectName, mangled_mname, INVOKEVIRTUAL,
                    sig, sig, null, jvm_params+1, true, null);
            }
            
            mname = mangled_mname;
        } else {
            // trait default OR top level.
            // DO NOT special case run() here and make it non-static
            // (that used to happen), as that's wrong. It's
            // addressed in the executable wrapper code instead.
            modifiers |= ACC_STATIC;
        }

        cg.generateActualMethodCode(modifiers, mname, sig, params, selfIndex,
                                    inAMethod, body, returnType);

    }


    /* The nested codegen of a body without static parameters of its own: where its
       where clause bounds a static parameter in scope, as a method's bounds its trait's,
       its types are read with those bounds, as a generic body's are (generateGenericMethodBody). */
    private CodeGen whereClauseBodyCodeGen(FnDecl x) {
        FnHeader header = x.getHeader();
        if (header.getWhereClause().isNone()) return new CodeGen(this);
        return new CodeGen(this, typeAnalyzer.extendJ(header.getStaticParams(), header.getWhereClause()));
    }

    /** Generate an actual Java method and body code from an Expr.
     *  Should be done within a nested codegen as follows:
     *  new CodeGen(this).generateActualMethodCode(...);
     */
    private void generateWrapperMethodCode(int modifiers, String mname, String wname, String sig,
                                          List<Param> params) {

        // ignore virtual, now.
        if (0 == (ACC_STATIC & modifiers))
            return;

        mv = cw.visitCGMethod(modifiers, wname, sig, null, null);
        mv.visitCode();

        // Need to copy the parameter across for the wrapper call.
        // Modifiers should tell us how to do the call, maybe?
        // Invokestatic, for now.

        int i = 0;

        for (Param p : params) {
            // Type ty = p.getIdType().unwrap();
            mv.visitVarInsn(ALOAD, i);
            i++;
        }

        mv.visitMethodInsn(INVOKESTATIC, packageAndClassName, mname, sig);

        methodReturnAndFinish();
    }

    /** Generate an actual Java method and body code from an Expr.
     *  Should be done within a nested codegen as follows:
     *  new CodeGen(this).generateActualMethodCode(...);
     */
    private void generateActualMethodCode(int modifiers, String mname, String sig,
                                          List<Param> params, int selfIndex,
                                          boolean inAMethod, Expr body,
                                          Type declaredResult) {

        mv = cw.visitCGMethod(modifiers, mname, sig, null, null);
        mv.visitCode();

        // Now inside method body. Generate code for the method
        // body. Start by binding the parameters and setting up the
        // initial locals.
        VarCodeGen selfVar = null;
        if (inAMethod) {
            selfVar = addSelf();
        }
        List<VarCodeGen> paramsGen = addParams(params, selfIndex);
        // Compile the body in the parameter environment

        body.accept(this);
        castToTypeBelow(body, declaredResult);
        try {
            exitMethodScope(selfIndex, selfVar, paramsGen);
        } catch (Throwable t) {
            throw new Error("\n"+NodeUtil.getSpan(body)+": Error trying to close method scope.\n" + mv.getText(),t);
        }
    }

    /**
     * @param params
     * @param selfIndex
     * @return
     */
    private List<VarCodeGen> addParams(List<Param> params, int selfIndex) {
        
        /* Special case 
         * If there is just one parameter, and it is a tuple, then we need to
         * monkey with the params a wee bit.
         */
        
        List<VarCodeGen> paramsGen = new ArrayList<VarCodeGen>(params.size());
        int index = 0;
        
        /* A declaration's one parameter (), which takes no JVM parameter, and one of a tuple
           type, which PARAMETERS spreads into the tuple's elements (Flatten). */
        TypeOrPattern lone = params.size() == 1 && selfIndex == Naming.NO_SELF && params.get(0).getIdType().isSome() ?
            params.get(0).getIdType().unwrap() : null;
        if (lone instanceof Type && NodeUtil.isVoidType((Type) lone))
            return paramsGen;
        if (lone instanceof Type && NamingCzar.spreadsTuple((Type) lone, Flatten.Role.PARAMETERS)) {
            Param p0 = params.get(0);
            TupleType tuple_type = (TupleType) lone;
            List<Type> tuple_types = tuple_type.getElements();
            Id tuple_name = p0.getName();
            String tuple_name_string = tuple_name.getText();
                        
            index = Naming.TUPLE_ORIGIN;
            for (Type t : tuple_types) {
                Id id = NodeFactory.makeId(tuple_name, tuple_name_string + index);
                Param p = NodeFactory.makeParam(id, t);
                VarCodeGen v = addParam(p);
                paramsGen.add(v);
                index++;
            }
            
            /* 
             * Next construct a local var, a tuple, from the parameters.
             * Perhaps it will go unused, in which case dead code elimination
             * in the JIT will clean it out for us.
             * 
             * First push everything, then invoke the appropriate static make
             * method from the tuple type, then add the result as a local var.
             */
            
            VarCodeGen vcg = new VarCodeGen.LocalVar(tuple_name, tuple_type, this);
            
            addLocalVar(vcg);
            paramsGen.add(vcg);
            
            index = Naming.TUPLE_ORIGIN;
            for (Type t : tuple_types) {
                Id id = NodeFactory.makeId(tuple_name, tuple_name_string + index);
                VarCodeGen vcge = getLocalVarOrNull(id);
                vcge.pushValue(mv);
                index++;
            }
            
            makeTupleOfSpecifiedType(tuple_type);
            
            vcg.assignValue(mv);
            
        } else {
            for (Param p : params) {
                if (index != selfIndex) {
                    VarCodeGen v = addParam(p);
                    paramsGen.add(v);
                }
                index++;
            }
        }
       
        return paramsGen;
    }

    private static final Modifiers fnDeclCompilableModifiers =
        Modifiers.GetterSetter.combine(Modifiers.IO).combine(
            Modifiers.Private).combine(Modifiers.Abstract).combine(Modifiers.Test).combine(
            Modifiers.Override);

    public void forFnDecl(FnDecl x) {
        /*
         * Cases for FnDecl:
         *
         * 1. top level
         *
         * 2. trait normal method. a. for trait itself, an abstract method in
         * generated interface (this may be handled elsewhere) b. for trait
         * defaults, a static method in SpringBoard
         *
         * 3. trait functional method a. for trait itself, a mangled-name
         * abstract method with self removed from the parameter list. (this may
         * be handled elsewhere) b. at top level, a functional wrapper with self
         * in original position, which invokes the interface method with self in
         * dotted position. NOTE THE POTENTIAL FOR OVERLOADING. c. for trait
         * defaults, a mangled-name static method with self in the first
         * parameter position (in SpringBoard).
         *
         * 4. object normal method a. a normal dotted method is generated
         *
         * 5. object functional method a. a mangled-name dotted method is
         * generated with self removed from the parameter list. b. at top level,
         * a functional wrapper with self in original position, which invokes
         * the interface method with self in dotted position. NOTE THE POTENTIAL
         * FOR OVERLOADING. Static overload resolution can be an optimization.
         */

        debug("forFnDecl ", x);
        FnHeader header = x.getHeader();

        List<Param> params = header.getParams();
        int selfIndex = NodeUtil.selfParameterIndex(params);

        // Someone had better get rid of anonymous names before they get to CG.
        IdOrOp name = (IdOrOp) header.getName();
        //IdOrOp uaname = (IdOrOp) x.getUnambiguousName();

        if (emittingFunctionalMethodWrappers) {
            if (selfIndex==Naming.NO_SELF)
                return; // Not functional = no wrapper needed.
        }

        Option<com.sun.fortress.nodes.Type> optReturnType = header.getReturnType();

        if (optReturnType.isNone())
            throw sayWhat(x, "Return type is not inferred.");

        com.sun.fortress.nodes.Type returnType = optReturnType.unwrap();

        if (name instanceof Id) {
            Id id = (Id) name;
            debug("forId ", id, " class = ", NamingCzar.jvmClassForSymbol(id));
        } else if (name instanceof Op) {
            Op op = (Op) name;
            Fixity fixity = op.getFixity();
            boolean isEnclosing = op.isEnclosing();
            Option<APIName> maybe_apiName = op.getApiName();
            debug("forOp ", op, " fixity = ", fixity, " isEnclosing = ",
                    isEnclosing, " class = ", NamingCzar.jvmClassForSymbol(op));
        } else {
            throw sayWhat(x, "Unhandled function name.");
        }

        List<StaticParam> sparams = header.getStaticParams();

        boolean canCompile =
	    // 14 Jul 2011: I think we can now handle throw properly, and throws clauses as such,
	    // once type-checked, do not require any special handling at the low (Java) level.  --Guy
	    //	    header.getThrowsClause().isNone() && // no throws clause
	    header.getContract().isNone() && // no contract
	    fnDeclCompilableModifiers.containsAll(header.getMods()) && // no unhandled modifiers
	    !inABlock; // no local functions

        if (!canCompile)
            throw sayWhat(x, "Don't know how to compile this kind of FnDecl.");

        boolean inAMethod = inAnObject || inATrait;
        boolean savedInAnObject = inAnObject;
        boolean savedInATrait = inATrait;
        boolean savedInAMethod = inAMethod;
        boolean savedEmittingFunctionalMethodWrappers = emittingFunctionalMethodWrappers;

        try {
            inAnObject = false;
            inATrait = false;

            if (emittingFunctionalMethodWrappers) {
                if (! sparams.isEmpty()) {
                    functionalMethodWrapper(x, (IdOrOp)name,  selfIndex, savedInATrait, sparams);
                } else {
                    functionalMethodWrapper(x, (IdOrOp)name,  selfIndex, savedInATrait, sparams);
                }
            } else {

                Option<Expr> optBody = x.getBody();
                if (optBody.isNone()) {
                    if (savedInATrait) return; // Nothing concrete to do; dumpSigs already generated abstract signature.
                    throw sayWhat(x, "Abstract function declarations are only supported in traits.");
                }
                Expr body = optBody.unwrap();

                // For now every Fortress entity is made public, with
                // namespace management happening in Fortress-land. Right?
                // [JWM:] we'll want to clamp down on this long-term, but
                // we have to get nesting right---we generate a pile of
                // class files for one Fortress component

                if (! sparams.isEmpty()) {
                    if (inAMethod) {
                        // A generic method in a trait or object.
                        // TODO no overload-disambiguation yet
                        generateGenericMethod(x, (IdOrOp)name,
                                selfIndex, savedInATrait, inAMethod);
                        // throw sayWhat(x, "Generic methods not yet implemented.");

                    } else {
                        List<StaticParam> tsp = null;
                        generateGenericFunctionClass(new FnNameInfo(x, tsp, thisApi()),
                                new GenericMethodBodyMakerFnDecl(x), (IdOrOp)name, selfIndex, null);
                    }
                 } else if (savedInATrait) {
                    generateTraitDefaultMethod(x, (IdOrOp)name,
                            params, selfIndex, returnType, body);
                 } else {
                    generateFunctionalBody(x, (IdOrOp)name,
                            params, selfIndex, returnType, savedInAMethod,
                            savedInAnObject, body);
                 }
            }

        } finally {
            inAnObject = savedInAnObject;
            inATrait = savedInATrait;
            emittingFunctionalMethodWrappers = savedEmittingFunctionalMethodWrappers;
        }

    }

    private String genericDecoration(FnDecl x, Naming.XlationData xldata) {
        List<StaticParam> sparams = x.getHeader().getStaticParams();
        return NamingCzar.genericDecoration(sparams, xldata, thisApi());
    }



    /**
     * @param selfIndex
     * @param cg
     * @param selfVar
     * @param paramsGen
     */
    private void exitMethodScope(int selfIndex, VarCodeGen selfVar, List<VarCodeGen> paramsGen) {

        for (int i = paramsGen.size() - 1; i >= 0; i--) {
            if (i != selfIndex) {
                VarCodeGen v = paramsGen.get(i);
                v.outOfScope(mv);
            }
        }
        if (selfVar != null)
            selfVar.outOfScope(mv);

        methodReturnAndFinish();
    }

    /**
     * @param x
     * @param params
     * @param selfIndex
     * @param name
     * @param savedInATrait
     * @param returnType
     */
    private void functionalMethodWrapper(FnDecl x, IdOrOp name,
            int selfIndex,
            boolean savedInATrait,
            List<StaticParam> f_method_static_params) {
        functionalMethodWrapper(x, name, selfIndex, savedInATrait, f_method_static_params, currentTraitObjectDecl);
    }
    
    private void functionalMethodWrapper(FnDecl x, IdOrOp name,
                                         int selfIndex,
                                         boolean savedInATrait,
                                         List<StaticParam> f_method_static_params,
                                         TraitObjectDecl ctod) {
        
        // FnHeader header = x.getHeader();
        TraitTypeHeader trait_header = ctod.getHeader();
        List<StaticParam> trait_sparams = trait_header.getStaticParams();
        //String uaname = NamingCzar.idOrOpToString(x.getUnambiguousName());

        FnHeader header = x.getHeader();
        List<Param> params = header.getParams();
        com.sun.fortress.nodes.Type returnType = header.getReturnType()
                .unwrap();
        com.sun.fortress.nodes.Type paramType = NodeUtil.getParamType(x);
        
        String sig = NamingCzar.jvmSignatureFor(paramType,
                returnType, component.getName());
        
        int modifiers = ACC_PUBLIC + ACC_STATIC;

        int invocation = savedInATrait ? INVOKEINTERFACE : INVOKEVIRTUAL;

        
        if (f_method_static_params.size() > 0) {
            /*
             * This is the generic method case, could also be of a generic class.
             * Note that the caller does not know the difference between this
             * generic function, and any other; however, that is apparent here
             * in the wrapper, and so the generic invocation must be open-coded.
             * 
             * The name has to look right for a generic function invocation.
             * 
             * Step 1: mangle name to generic form.
             * 
             * Step 2: emit a generic forwarding method with a body that
             * invokes the appropriate dotted method.  This is not a standard
             * forwarding wrapper, at least not yet.
             * 
             * Step 3: call the appropriate, returned, closure.
             */
            
            /* The closure's class is a template over the trait's or object's static
               parameters, followed by the method's own, as its schema lists them; a call
               names it at the receiver's instance of the first (forFunctionalRef). */
            PCNforClosure pair = nonCollidingClosureName(new FnNameInfo(x, trait_sparams, thisApi()), Naming.NO_SELF, name,
                    Useful.concat(trait_sparams, f_method_static_params), this.packageAndClassName);
            
            String PCN = pair.PCN;
            String PCNOuter = pair.PCNOuter;
            Naming.XlationData xldata = pair.xldata;
                        
            // System.err.println(PCN);

            CodeGen cg = new CodeGen(this);
            cg.cw = new CodeGenClassWriter(ClassWriter.COMPUTE_FRAMES, cw);
            
            ArrayList<InitializedStaticField> isf_list = new ArrayList<InitializedStaticField>();

            // This creates the closure bits
            String forwarding_method_name =
                InstantiatingClassloader.closureClassPrefix(PCN, cg.cw, PCN, sig, null, isf_list);

            // Need to invoke a generic method
            cg.mv = cg.cw.visitCGMethod(modifiers, forwarding_method_name, sig, null, null);
            cg.mv.visitCode();
            
            // DRC WIP
            
            // Create a modified fndecl (same as done for the generic method
            // itself) in order to obtain the proper schema for the call.
            FnDecl new_fndecl = convertGenericMethodToClosureDecl(x, selfIndex,
                    x.getInfo().getSpan());
            
            // Next need to perform a generic method invocation.

//            FnNameInfo fnni = new FnNameInfo(new_fndecl, thisApi());
//            String dottedName = Naming.fmDottedName(singleName(name), selfIndex);
//            ArrowType invoked_at = fndeclToType(new FnNameInfo(new_fndecl, thisApi()), selfIndex);
//            String method_name2 = genericMethodName(dottedName, invoked_at);
            String method_name = NamingCzar.genericMethodName(new FnNameInfo(new_fndecl, trait_sparams, thisApi()), selfIndex, thisApi());
//            String alt_method_name = genericMethodName(fnni, selfIndex);
//            if (! method_name.equals(method_name2)) {
//                throw new Error("mismatched names:\n" + method_name + "\n" + method_name2+ "\n" + alt_method_name);
//            }
            // don't need String method_closure_name = genericMethodClosureName(dottedName, invoked_at);

            Param self_param = params.get(selfIndex);
            Type self_type = (Type) self_param.getIdType().unwrap(); // better not be a pattern
            
            String string_sargs = NamingCzar.genericDecoration(self_type, f_method_static_params, null, thisApi());
            
            // Obtain self
            cg.mv.visitVarInsn(ALOAD, selfIndex);

            Type prepended_domain = null;
            if (! (paramType instanceof TupleType) || selfIndex == 0) {
                prepended_domain = paramType;
            } else {
                TupleType tpt = (TupleType) paramType;
                List<Type> lt = tpt.getElements();
                // need to fix the list call
                prepended_domain = NodeFactory.makeTupleType(paramType.getInfo().getSpan(), new SwappedList<Type>(lt, selfIndex));
            }
            
            // find closure
            String castToArrowType = cg.emitFindGenericMethodClosure(
                    method_name, self_type, prepended_domain, returnType,
                    string_sargs, true);
            
            // generic method closure (gmc) signature
            String gmc_sig = NamingCzar.jvmSignatureFor(prepended_domain, returnType, thisApi());
            
            SignatureParser sp = new SignatureParser(gmc_sig);

            int parsed_arg_cursor = 1;
            
            // Push params
            InstantiatingClassloader.pushParamsNotSelf(selfIndex, params.size(), null, cg.mv,
                    sp, parsed_arg_cursor);
            
            // invoke closure
            cg.emitInvokeGenericMethodClosure(gmc_sig,
                    castToArrowType);            
            
            cg.mv.visitInsn(ARETURN);
            cg.mv.visitMaxs(Naming.ignoredMaxsParameter, Naming.ignoredMaxsParameter);            
        //            cg.mv.visitMaxs(2, 3);
            cg.mv.visitEnd();
            
            InstantiatingClassloader.optionalStaticsAndClassInitForTO(isf_list, cg.cw);
            
            cg.cw.dumpClass(PCNOuter, xldata);



        } else {
        
            String dottedName = Naming.fmDottedName(singleName(name), selfIndex);
        if (trait_sparams.size() == 0) {

            // Check for sparams on the function itself; if so, emit a generic
            // function performing a generic dispatch.
            
            // TODO different collision rules for top-level and for methods.
            String mname = nonCollidingSingleName(name, sig);

            functionalForwardingMethod(cw, mname, sig, traitOrObjectName,
                    dottedName, selfIndex, params.size(), savedInATrait);
            
        } else {

            functionalMethodOfGenericTraitObjectWrapper(x, trait_sparams,
                    sig, invocation, dottedName, selfIndex,
                    params, modifiers);

        }
        }

    }

    /**
     * Newspeak for forwarding; the old forwarding method code is too atrocious for words.
     * 
     * @param cw
     * @param generated_method_name
     * @param generated_method_sig
     * @param invoked_method_trait_object
     * @param invoked_method_name
     * @param self_index
     * @param n_params_including_self
     * @param is_a_trait
     */
    static void functionalForwardingMethod(
            ClassVisitor cw,
            String generated_method_name,
            String generated_method_sig,
            String invoked_method_trait_object,
            String invoked_method_name,
            int self_index,
            int n_params_including_self,
            boolean is_a_trait
            ) {
        String invoked_method_sig = Naming.removeNthSigParameter(generated_method_sig, self_index);
        String self_sig = Naming.nthSigParameter(generated_method_sig, self_index);
        self_sig.substring(1, self_sig.length()-1); // Strip off L;
        
        String ret_type = Naming.sigRet(invoked_method_sig);
        
        MethodVisitor mv = cw.visitMethod(ACC_STATIC + ACC_PUBLIC, generated_method_name, generated_method_sig, null, null);
        mv.visitCode();
        mv.visitVarInsn(ALOAD, self_index);
        // If the self_sig does not match the type that we are about to invoke,
        // cast it.
        if (! self_sig.equals(invoked_method_trait_object)) {
            InstantiatingClassloader.generalizedCastTo(mv, invoked_method_trait_object);
        }
        // push parameters, except for self
        for (int i = 0; i < n_params_including_self; i++)
            if (i != self_index) {
                mv.visitVarInsn(ALOAD, i);
            }
        
        // invoke
        mv.visitMethodInsn(is_a_trait ? INVOKEINTERFACE : INVOKEVIRTUAL, invoked_method_trait_object, invoked_method_name, invoked_method_sig);

        
        // This will need to generalize for covariant types, I expect
        if (ret_type.startsWith(Naming.TUPLE_OX) ||
                ret_type.startsWith(Naming.ARROW_OX) ) {
            InstantiatingClassloader.generalizedCastTo(mv, ret_type);
        }
        mv.visitInsn(ARETURN);

        mv.visitMaxs(2, 3);
        mv.visitEnd();

    }

    /**
     * @param x
     * @param name
     * @param f_method_static_params
     * @return
     */
    public PCNforClosure nonCollidingClosureName(FnNameInfo x, int self_index, IdOrOp name,
            List<StaticParam> f_method_static_params, String packageAndClassName) {
        ArrowType at = x.functionArrowType(); // type schema from old
        String generic_arrow_type = NamingCzar.jvmTypeDesc(at, thisApi(), Flatten.Role.CLASS);
        return nonCollidingClosureName(generic_arrow_type, self_index, name, f_method_static_params,
                packageAndClassName);
    }
    /**
     * @param generic_arrow_type
     * @param name
     * @param f_method_static_params
     * @return
     */
    public PCNforClosure nonCollidingClosureName(String generic_arrow_type, int self_index, IdOrOp name,
                List<StaticParam> f_method_static_params, String packageAndClassName) {
        PCNforClosure pair = new PCNforClosure();
        
        pair.xldata = 
            xlationData(Naming.FUNCTION_GENERIC_TAG);
        
        String sparams_part = NamingCzar.genericDecoration(f_method_static_params,
                pair.xldata, thisApi());


        /* What's going on here, is that the method name needs to ignore the
           self parameter (it has to override from trait to object, etc.)
           But the class name for the closure has to be qualified to avoid
           collisions. */
         
        String mname = self_index == Naming.NO_SELF ?
                singleName(name) :
                Naming.fmDottedName(singleName(name), self_index);
        
        // This is not quite general enough, yet -- need to be clear on
        // where the static parameters go in the generic-generic case.
        
        /* The class takes the declaration's own name where a dispatch class of the component
           takes the plain one: else the two would clash on the class file's name. */
        mname = NamingCzar.ownName(mname, topLevelOverloadedNamesAndSigs.takes(
                Naming.genericFunctionPkgClass(packageAndClassName, mname, sparams_part, generic_arrow_type)));
        pair.PCN =
            Naming.genericFunctionPkgClass(packageAndClassName, mname,
                                               sparams_part, generic_arrow_type);
        pair.PCNOuter =
            Naming.genericFunctionPkgClass(packageAndClassName, mname,
                        Naming.makeTemplateSParams(sparams_part) , generic_arrow_type);
        
        return pair;
    }


    /**
     * @param mname
     * @param sparams_part
     * @param sig
     * @param generic_arrow_type
     * @param invocation
     * @param dottedName
     * @param selfIndex
     * @param params
     * @param modifiers
     */
    private void functionalMethodOfGenericTraitObjectWrapper(
            FnDecl x,
            List<StaticParam> static_params, String sig, 
            int invocation, String dottedName, int selfIndex,
            List<Param> params, int modifiers) {
                
        List<StaticParam> tsp = currentTraitObjectDecl.getHeader().getStaticParams();

        PCNforClosure pair = nonCollidingClosureName(new FnNameInfo(x, tsp, thisApi()), Naming.NO_SELF,
                (IdOrOp) x.getHeader().getName(),
                static_params, this.packageAndClassName);
        
        String PCN = pair.PCN;
        String PCNOuter = pair.PCNOuter;
        Naming.XlationData xldata = pair.xldata;

        // System.err.println(PCN);

        CodeGen cg = new CodeGen(this);
        cg.cw = new CodeGenClassWriter(ClassWriter.COMPUTE_FRAMES, cw);
        
        ArrayList<InitializedStaticField> isf_list = new ArrayList<InitializedStaticField>();

        // This creates the closure bits
        String forwarding_method_name =
            InstantiatingClassloader.closureClassPrefix(PCN, cg.cw, PCN, sig, null, isf_list);

        InstantiatingClassloader.forwardingMethod(cg.cw, forwarding_method_name, modifiers,
                selfIndex,
                //traitOrObjectName+sparams_part,
                traitOrObjectName,
                dottedName, invocation, sig, sig,
                params.size(), true, null);

        InstantiatingClassloader.optionalStaticsAndClassInitForTO(isf_list, cg.cw);
        
        cg.cw.dumpClass(PCNOuter, xldata);
        
        //used when we need to infer static parameters at runtime
//        CodeGen cg2 = new CodeGen(this);
//        cg2.generateRuntimeInstantiationClass(PCNOuter, sparams_part.split(",").length);
    }


    /**
     * @param cg
     */

    private void methodReturnAndFinish() {
        mv.visitInsn(ARETURN);
        mv.visitMaxs(Naming.ignoredMaxsParameter, Naming.ignoredMaxsParameter);
        mv.visitEnd();
    }

    public void forTupleExpr(TupleExpr x) {
        List<Expr> exprs = x.getExprs();
        Type t = x.getInfo().getExprType().unwrap();
        evaluateSubExprsAppropriately(x, t, exprs);
        // Invoke Tuple[\ whatever \].make(Object;Object;Object;etc)
        makeTupleOfSpecifiedType(t);

    }

    /**
     * @param t
     */
    private void makeTupleOfSpecifiedType(Type t) {
        makeTupleOfSpecifiedType(mv, t);
    }

    /* The same, in the method that m writes. */
    private void makeTupleOfSpecifiedType(MethodVisitor m, Type t) {
        String tcn =  NamingCzar.jvmTypeDesc(t, thisApi(), Flatten.Role.CLASS);
        String arg_sig = NamingCzar.jvmTypeDesc(t, thisApi(), Flatten.Role.PARAMETERS);
        String sig = Naming.makeMethodDesc(arg_sig,Naming.internalToDesc(tcn));
        tcn = "Concrete" + tcn;
        m.visitMethodInsn(INVOKESTATIC,
                tcn,
                "make",
                sig);
    }

    /**
     * The class that the code generator writes for a function expression, a local function or a
     * task, named stem: where its code names the free type variables fvts, a template over them,
     * the class stem⟦T1,...,Tn⟧ written to the file stem⟦⟧ with translation data that gives each
     * Ti as a type parameter, which the class loader reads to instantiate it; else the class stem
     * itself, with no data.
     */
    private static PCNforClosure templateOverFreeTypes(String stem, BASet<VarType> fvts) {
        PCNforClosure names = new PCNforClosure();
        names.PCN = stem;
        names.PCNOuter = stem;
        if (fvts != null && fvts.size() > 0) {
            names.PCN += Useful.listInDelimiters(Naming.LEFT_OXFORD, fvts, Naming.RIGHT_OXFORD);
            names.PCNOuter += Naming.LEFT_OXFORD + Naming.RIGHT_OXFORD;
            names.xldata = xlationData(Naming.FUNCTION_GENERIC_TAG);
            for (VarType v : fvts)
                names.xldata.addKindAndNameToStaticParams(Naming.XL_TYPE, v.getName().getText());
        }
        return names;
    }

    public void forFnExpr(FnExpr x) {
        debug("forFnExpr ", x);
        FnHeader header = x.getHeader();
        Expr body = x.getBody();
        List<Param> params = header.getParams();
        Option<Type> returnType = header.getReturnType();
        if (!returnType.isSome())
            throw new CompilerError(x, "No return type");
        Type rt = returnType.unwrap();
        BASet<VarType> fvts = fvt.freeVarTypes(x);
        // This below catches references to the "self" type in a generic context.
        // It appears as the up-pointing-finger VarType of "self".
        // This may not catch all references to the type; that needs to be
        // figured out later, as tests go blooie.  The signature of this error
        // would be unreplaced occurrences of the up-arrow in executed code,
        // leading to verify errors of various sorts.
        List<VarCodeGen> freeVars = getFreeVars(body, fvts);

        //      Create the Class
        String desc = NamingCzar.makeAbstractArrowDescriptor(params, rt, thisApi());
        String idesc = NamingCzar.makeArrowDescriptor(params, rt, thisApi());
        CodeGen cg = new CodeGen(this);
        cg.cw = new CodeGenClassWriter(ClassWriter.COMPUTE_FRAMES, cw);
        cg.cw.visitSource(NodeUtil.getSpan(x).begin.getFileName(), null);

        PCNforClosure names = templateOverFreeTypes(
            NamingCzar.gensymArrowClassName(Naming.deDot(thisApi().getText()), x.getInfo().getSpan(),
                                            closureClassNames), fvts);
        String className = names.PCN;
        debug("forFnExpr className = ", className, " desc = ", desc);
        cg.lexEnv = cg.createTaskLexEnvVariables(className, freeVars);
        cg.cw.visit(InstantiatingClassloader.JVM_BYTECODE_VERSION, ACC_PUBLIC + ACC_SUPER,
                    className, null, desc, new String[] {idesc});

        // Generate the constructor (initializes captured free vars from param list)
        String init = taskConstructorDesc(freeVars);
        cg.generateFnExprInit(desc, init, freeVars);


        String applyDesc = NamingCzar.jvmSignatureFor(params, NamingCzar.jvmTypeDesc(rt, thisApi(), Flatten.Role.RESULT),
                                                      thisApi());

        // Generate the apply method
        // System.err.println(idesc+".apply"+applyDesc+" gen in "+className);
        cg.mv = cg.cw.visitCGMethod(ACC_PUBLIC, Naming.APPLY_METHOD, applyDesc, null, null);
        cg.mv.visitCode();

        // Since we call this virtually we need a slot for the arrow implementation of this object.
        cg.mv.reserveSlot0();
        
        cg.addParams(params, Naming.NO_SELF);
        
        body.accept(cg);
        cg.castToTypeBelow(body, rt);

        cg.methodReturnAndFinish();
        cg.cw.dumpClass(names.PCNOuter, names.xldata);
        constructWithFreeVars(className, freeVars, init);
    }

    /**
     * A block's local functions, each compiled as a closure of its own class,
     * made as forFnExpr makes a function expression's.  The closures of the
     * group are all made before the block's body runs; each reaches itself
     * as the closure's own this, and each sibling that it names through a
     * field of its class, set once, right after the whole group is made.
     * The block's body then runs with each name bound to its closure.
     */
    public void forLetFn(LetFn x) {
        debug("forLetFn ", x);
        List<FnDecl> fns = x.getFns();

        Set<String> seen = new HashSet<String>();
        for (FnDecl f : fns) {
            FnHeader h = f.getHeader();
            if (!h.getStaticParams().isEmpty())
                throw sayWhat(f, "Can't compile a local function with static parameters of its own yet");
            if (!seen.add(NodeUtil.nameString(h.getName())))
                throw sayWhat(f, "Can't compile overloaded local functions yet");
            if (!Modifiers.IO.containsAll(h.getMods()))
                throw sayWhat(f, "Can't compile a local function with this modifier yet");
            if (h.getContract().isSome())
                throw sayWhat(f, "Can't compile a local function with a contract yet");
            if (f.getBody().isNone())
                throw sayWhat(f, "A local function without a body");
            if (h.getReturnType().isNone())
                throw sayWhat(f, "Return type is not inferred.");
        }

        CodeGen cg = new CodeGen(this);

        // Bind each name of the group to a local of the function's arrow type.
        int n = fns.size();
        List<VarCodeGen> group = new ArrayList<VarCodeGen>(n);
        for (FnDecl f : fns) {
            localFunctionNames.add(f.getUnambiguousName().getText());
            VarCodeGen v = new VarCodeGen.LocalVar((IdOrOp) f.getHeader().getName(),
                                                   localFunctionArrowType(f), cg);
            group.add(v);
            cg.addLocalVar(v);
        }

        // Make each closure, its siblings left null for now.
        List<String> classNames = new ArrayList<String>(n);
        List<List<VarCodeGen>> siblings = new ArrayList<List<VarCodeGen>>(n);
        for (int i = 0; i < n; i++) {
            List<VarCodeGen> sibs = new ArrayList<VarCodeGen>();
            classNames.add(cg.localFunctionClosure(fns.get(i), group.get(i), group, sibs));
            siblings.add(sibs);
            group.get(i).assignValue(mv);
        }

        // Tie the group: give each closure the siblings that it names.
        for (int i = 0; i < n; i++) {
            for (VarCodeGen s : siblings.get(i)) {
                group.get(i).pushValue(mv);
                mv.visitTypeInsn(CHECKCAST, classNames.get(i));
                s.pushValue(mv);
                mv.visitFieldInsn(PUTFIELD, classNames.get(i), s.getName(),
                                  NamingCzar.jvmTypeDesc(s.fortressType, thisApi(), Flatten.Role.FIELD));
            }
        }

        x.getBody().accept(cg);

        for (int i = n - 1; i >= 0; i--)
            group.get(i).outOfScope(mv);
    }

    /** The arrow type of a local function, from its parameters' declared
     *  types to its return type, written or inferred by the checker. */
    private Type localFunctionArrowType(FnDecl f) {
        FnHeader h = f.getHeader();
        Span span = NodeUtil.getSpan(f);
        // A varargs parameter is the domain's varargs part.
        Type d = NodeUtil.getParamType(h.getParams(), span);
        return NodeFactory.makeArrowType(span, d, h.getReturnType().unwrap());
    }

    /**
     * Emits the closure class of one local function, as forFnExpr emits a
     * function expression's, and leaves a new closure on the stack.  The
     * closure captures the free variables of its body that the block's
     * context binds; of its group, it reaches itself as this, and each
     * sibling that it names through a field that the caller sets once the
     * whole group is made (forLetFn).  Those siblings go in sibsOut.
     */
    private String localFunctionClosure(FnDecl f, VarCodeGen me, List<VarCodeGen> group,
                                        List<VarCodeGen> sibsOut) {
        FnHeader header = f.getHeader();
        List<Param> params = header.getParams();
        Type rt = header.getReturnType().unwrap();
        Expr body = f.getBody().unwrap();

        BASet<VarType> fvts = new BASet<VarType>(NodeComparator.varTypeComparer);
        BASet<VarType> declared = fvt.freeVarTypes(f);
        if (declared != null) fvts.addAll(declared);
        List<VarCodeGen> allFree = getFreeVars(body, fvts);

        List<VarCodeGen> freeVars = new ArrayList<VarCodeGen>();
        boolean namesItself = false;
        for (VarCodeGen v : allFree) {
            if (v == me) namesItself = true;
            else if (group.contains(v)) sibsOut.add(v);
            else freeVars.add(v);
        }

        String desc = NamingCzar.makeAbstractArrowDescriptor(params, rt, thisApi());
        String idesc = NamingCzar.makeArrowDescriptor(params, rt, thisApi());
        CodeGen cg = new CodeGen(this);
        cg.cw = new CodeGenClassWriter(ClassWriter.COMPUTE_FRAMES, cw);
        cg.cw.visitSource(NodeUtil.getSpan(f).begin.getFileName(), null);

        PCNforClosure names = templateOverFreeTypes(
            NamingCzar.gensymArrowClassName(Naming.deDot(thisApi().getText()), f.getInfo().getSpan(),
                                            closureClassNames), fvts);
        String className = names.PCN;
        debug("forLetFn className = ", className, " desc = ", desc);

        cg.lexEnv = cg.createTaskLexEnvVariables(className, freeVars);
        for (VarCodeGen s : sibsOut)
            cg.lexEnv.put(s.getName(), new LocalFunctionSiblingVar(s, className, thisApi(), cg.cw));
        if (namesItself)
            cg.lexEnv.put(me.getName(), new LocalFunctionSelfVar(me));

        cg.cw.visit(InstantiatingClassloader.JVM_BYTECODE_VERSION, ACC_PUBLIC + ACC_SUPER,
                    className, null, desc, new String[] {idesc});

        String init = taskConstructorDesc(freeVars);
        cg.generateFnExprInit(desc, init, freeVars);

        String applyDesc = NamingCzar.jvmSignatureFor(params, NamingCzar.jvmTypeDesc(rt, thisApi(), Flatten.Role.RESULT),
                                                      thisApi());
        cg.mv = cg.cw.visitCGMethod(ACC_PUBLIC, Naming.APPLY_METHOD, applyDesc, null, null);
        cg.mv.visitCode();
        cg.mv.reserveSlot0();
        cg.addParams(params, Naming.NO_SELF);

        body.accept(cg);
        cg.castToTypeBelow(body, rt);

        cg.methodReturnAndFinish();
        cg.cw.dumpClass(names.PCNOuter, names.xldata);
        constructWithFreeVars(className, freeVars, init);
        return className;
    }

    /** In a local function's closure, a sibling of its group: a field of the
     *  closure, which the block sets once, right after the group is made. */
    private static final class LocalFunctionSiblingVar extends VarCodeGen {
        private final String closureClass;
        private final String desc;

        LocalFunctionSiblingVar(VarCodeGen v, String closureClass, APIName api, ClassVisitor cw) {
            super(v.getName(), v.fortressType);
            this.closureClass = closureClass;
            this.desc = NamingCzar.jvmTypeDesc(v.fortressType, api, Flatten.Role.FIELD);
            cw.visitField(ACC_PUBLIC, v.getName(), desc, null, null);
        }

        public void pushValue(CodeGenMethodVisitor mv) {
            mv.visitVarInsn(ALOAD, mv.getThis());
            mv.visitFieldInsn(GETFIELD, closureClass, getName(), desc);
        }

        public void assignValue(CodeGenMethodVisitor mv) {
            throw new CompilerError("Invalid assignment to the local function " + getName());
        }

        public void outOfScope(CodeGenMethodVisitor mv) {
        }
    }

    /** In a local function's closure, the function itself: the closure's this. */
    private static final class LocalFunctionSelfVar extends VarCodeGen {
        LocalFunctionSelfVar(VarCodeGen v) {
            super(v.getName(), v.fortressType);
        }

        public void pushValue(CodeGenMethodVisitor mv) {
            mv.visitVarInsn(ALOAD, mv.getThis());
        }

        public void assignValue(CodeGenMethodVisitor mv) {
            throw new CompilerError("Invalid assignment to the local function " + getName());
        }

        public void outOfScope(CodeGenMethodVisitor mv) {
        }
    }


    /**
     * Creates a name that will not collide with any overloaded functions
     * (the overloaded name "wins" because if it is exported, this one is not).
     *
     * @param name
     * @param sig The jvm signature for a method, e.g., (ILjava/lang/Object;)D
     * @return
     */
    private String nonCollidingSingleName(IdOrOpOrAnonymousName name, String sig) {
        String mname = singleName(name);
        return NamingCzar.ownName(mname, topLevelOverloadedNamesAndSigs.takes(NamingCzar.OverloadNames.method(mname, sig)));
    }

    /**
     * Method name, with symbolic-freedom-mangling applied
     *
     * @param name
     * @return
     */
    static private String singleName(IdOrOpOrAnonymousName name) {
        String nameString = NamingCzar.idOrOpToString((IdOrOp)name);
        String mname = nameString; // Naming.mangleIdentifier(nameString);
        return mname;
    }

    private static boolean isBoring(String name) {
        for (int i = 0; i < name.length(); i++) {
            char ch = name.charAt(i);
            if (i == 0 ? Character.isJavaIdentifierStart(ch) : Character.isJavaIdentifierPart(ch))
                continue;
            return false;
        }
        return true;
    }

    private static String makeBoring(String name) {
        StringBuilder b = new StringBuilder();

        for (int i = 0; i < name.length(); i++) {
            char ch = name.charAt(i);
            if (i == 0 ? Character.isJavaIdentifierStart(ch) : Character.isJavaIdentifierPart(ch)) {
                b.append(ch);
            } else {
                b.append('x');
                b. append(Integer.toHexString(ch));
            }
        }
        return b.toString();
    }

    /** The unambiguous names of the local functions that forLetFn has bound,
     *  shared by every CodeGen of one component. */
    private Set<String> localFunctionNames;

    /** The class names given so far to the function expressions and local
     *  functions of the component (NamingCzar.gensymArrowClassName), and to
     *  the dispatch methods of its calls with a type assumption at some
     *  arguments (partiallyAssumedCall), shared by every CodeGen of one component. */
    private Set<String> closureClassNames;

    /** The binding of a reference to a local function, which names only
     *  local functions of a block, or null. */
    private VarCodeGen localFunctionOrNull(FnRef x) {
        if (!x.getStaticArgs().isEmpty() || x.getNames().isEmpty())
            return null;
        for (IdOrOp n : x.getNames())
            if (n.getApiName().isSome() || !localFunctionNames.contains(n.getText()))
                return null;
        return getLocalVarOrNull(x.getOriginalName());
    }

    /* The argument that a call's parameter of arrow type receives, and that type, while the
       argument is compiled (receiveAt); forFnRef reads them for an overloaded name. */
    private Expr receivedFnRef = null;
    private Type receivedArrow = null;

    private void receiveAt(Expr arg, Type t) {
        if (arg instanceof FnRef && t instanceof ArrowType) {
            receivedFnRef = arg;
            receivedArrow = t;
        }
    }

    private static void arrowsOf(Type t, List<ArrowType> out) {
        if (t instanceof ArrowType) out.add((ArrowType) t);
        else if (t instanceof IntersectionType)
            for (Type e : ((IntersectionType) t).getElements()) arrowsOf(e, out);
    }

    private boolean lteqOrFalse(Type s, Type t) {
        try {
            return typeAnalyzer.lteq(s, t);
        } catch (RuntimeException e) {
            return false;
        }
    }

    /*
     * The declaration of an overloaded name, one of the arrows of its type it, that a value
     * received at the arrow type received takes: the most specific declaration without
     * static parameters whose domain holds received's, as a call with arguments of
     * received's domain would choose (Specification/basic/functions.tex, "Function
     * Applications").  Its plain name at its signature is the declaration, or the dispatch
     * among it and the declarations more specific than it.  Null where nothing receives the
     * value or no declaration is the most specific.
     */
    private ArrowType declarationReceivedAt(IntersectionType it, Type received) {
        if (!(received instanceof ArrowType)) return null;
        Type domain = ((ArrowType) received).getDomain();
        List<ArrowType> arrows = new ArrayList<ArrowType>();
        arrowsOf(it, arrows);
        List<ArrowType> applicable = new ArrayList<ArrowType>();
        for (ArrowType a : arrows)
            if (a.getInfo().getStaticParams().isEmpty() && lteqOrFalse(domain, a.getDomain()))
                applicable.add(a);
        for (ArrowType a : applicable) {
            boolean least = true;
            for (ArrowType b : applicable)
                if (b != a && !lteqOrFalse(a.getDomain(), b.getDomain())) { least = false; break; }
            if (least) return a;
        }
        return null;
    }

    /* The declaration whose closure an overloaded name as a value is: the class and the
       method that the closure invokes, the method's arrow type, and the api in which that
       type's names are read. */
    private static final class DeclaredValue {
        final Pair<String, String> classAndMethod;
        final ArrowType arrow;
        final APIName typesIn;
        DeclaredValue(Pair<String, String> classAndMethod, ArrowType arrow, APIName typesIn) {
            this.classAndMethod = classAndMethod;
            this.arrow = arrow;
            this.typesIn = typesIn;
        }
    }

    /*
     * The declaration of the overloaded name x at the arrow taken: the member of x's overload
     * declaration, which the overload rewriter wrote with each member's api, whose signature
     * is taken's, by its own name in the component or api that declares it, as a call of it
     * names it; where the api's cover drops the member, the api's uncovered declaration above
     * it, which dispatches to it, as a direct call names it (coveredApiCallTarget).  Null where
     * no member has that signature.
     */
    private DeclaredValue declarationAt(FunctionalRef x, ArrowType taken) {
        String sig = NamingCzar.jvmTypeDesc(taken, component.getName(), Flatten.Role.METHOD);
        String overloaded = x.getNames().get(0).getText();
        for (Decl d : component.getDecls()) {
            if (!(d instanceof _RewriteFnOverloadDecl) ||
                !((_RewriteFnOverloadDecl) d).getName().getText().equals(overloaded))
                continue;
            for (IdOrOp fn : ((_RewriteFnOverloadDecl) d).getFns()) {
                Option<APIName> fnapi = fn.getApiName();
                APIName a = fnapi.isSome() ? fnapi.unwrap() : thisApi();
                Set<Function> fs = fnapi.isSome() ?
                    env.api(a).functions().matchFirst(NodeFactory.makeLocalIdOrOp(fn)) :
                    ci.functions().matchFirst(fn);
                for (Function f : fs) {
                    if (!f.staticParameters().isEmpty() || !NamingCzar.jvmSignatureFor(f, a).equals(sig))
                        continue;
                    Function w = fnapi.isSome() ? apiDeclarationAbove(a, f) : null;
                    if (w == null)
                        return new DeclaredValue(new Pair<String, String>(NamingCzar.apiAndMethodToMethodOwner(a, f),
                                                                          NamingCzar.apiAndMethodToMethod(a, f)),
                                                 taken, thisApi());
                    scala.Option<ArrowType> wa = STypesUtil.makeArrowFromFunctional(w, true);
                    if (wa.isEmpty())
                        return null;
                    return new DeclaredValue(new Pair<String, String>(NamingCzar.apiAndMethodToMethodOwner(a, w),
                                                                      NamingCzar.apiAndMethodToMethod(a, w)),
                                             wa.get(), a);
                }
            }
        }
        return null;
    }

    /* The number of arguments that every declaration of an overloaded name as a value takes. */
    private int overloadedValueArity(FnRef x, IntersectionType it) {
        List<ArrowType> arrows = new ArrayList<ArrowType>();
        arrowsOf(it, arrows);
        int k = -1;
        for (ArrowType a : arrows) {
            Type d = a.getDomain();
            int n = d instanceof TupleType ? ((TupleType) d).getElements().size() : 1;
            if (!a.getInfo().getStaticParams().isEmpty() ||
                (d instanceof TupleType && ((TupleType) d).getVarargs().isSome()) ||
                (k >= 0 && n != k))
                throw sayWhat(x, "Can't compile an overloaded function as a value that no arrow type receives yet, " +
                              "where a declaration has static parameters or varargs, or the declarations take different numbers of arguments");
            k = n;
        }
        return k;
    }

    // Setting up the alias table which we will refer to at runtime.
    public void forFnRef(FnRef x) {
        debug("forFnRef ", x);
        // A local function's name: its closure, bound in the block's lexical environment.
        VarCodeGen local = localFunctionOrNull(x);
        if (local != null) {
            local.pushValue(mv);
            return;
        }
        if (fnRefIsApply) {
            forFunctionalRef(x);
            return;
        }

        // Not entirely sure about this next bit; how are function-valued parameters referenced?
        VarCodeGen fn = getLocalVarOrNull(x.getOriginalName());
        if (fn != null)
            throw sayWhat(x, "Haven't figured out references to local/parameter functions yet");

        Pair<String, String> pc_and_m= functionalRefToPackageClassAndMethod(x);

        List<StaticArg> sargs = x.getStaticArgs();
        if (NamingCzar.instantiatedGenericDecoration(sargs, thisApi()).length() > 0) {
            TraitType receiver = receiverOfTemplate(x, x.getOverloadingType().unwrap(null), sargs);
            if (receiver != null)
                sargs = templateStaticArgs(x, receiver, sargs);
            Pair<String, String> template =
                genericTemplate(x, pc_and_m.first(), pc_and_m.second(),
                                NamingCzar.instantiatedGenericDecoration(sargs, thisApi()), sargs,
                                x.getOverloadingType().unwrap(null));
            mv.visitFieldInsn(GETSTATIC, template.first(), Naming.CLOSURE_FIELD_NAME, template.second());

        } else { // not generic reference.

            com.sun.fortress.nodes.Type arrow = exprType(x);
            com.sun.fortress.nodes.Type resolveAt = arrow;
            APIName typesIn = thisApi();
            int savedParamCount = paramCount;
            Pair<String, String> method_and_signature;
            try {
                if (arrow instanceof IntersectionType) {
                    /* An overloaded name as a value, which no application gives a number of
                       arguments: its closure is the declaration that the receiving arrow type
                       takes, else the overloaded function at the number of arguments that
                       all its declarations take. */
                    IntersectionType it = (IntersectionType) arrow;
                    ArrowType taken = declarationReceivedAt(it, x == receivedFnRef ? receivedArrow : null);
                    DeclaredValue declared = taken == null ? null : declarationAt(x, taken);
                    if (declared != null) {
                        arrow = resolveAt = declared.arrow;
                        typesIn = declared.typesIn;
                        pc_and_m = declared.classAndMethod;
                    } else {
                        paramCount = overloadedValueArity(x, it);
                        arrow = OverloadSet.getArrow(it, paramCount, typeAnalyzer);
                    }
                }
                method_and_signature = resolveMethodAndSignature(x, resolveAt, pc_and_m.second());
            } finally {
                paramCount = savedParamCount;
            }
            /* we now have package+class, method name, and signature.
             * Emit a static reference to a field in package/class/method+envelope+mangled_sig.
             * Classloader will see this, and it will trigger demangling of the name, to figure
             * out the contents of the class to be loaded.
             */
            String arrow_desc = NamingCzar.jvmTypeDesc(arrow, typesIn, Flatten.Role.FIELD);
            String arrow_type = NamingCzar.jvmTypeDesc(arrow, typesIn, Flatten.Role.CLASS);
            String PCN = pc_and_m.first() + "$" +

            method_and_signature.first() +
            Naming.ENVELOPE + "$"+ // "ENVELOPE"
            arrow_type;
            /* The suffix will be
             * (potentially mangled)
             * functionName<ENVELOPE>closureType (which is an arrow)
             *
             * must generate code for the class with a method apply, that
             * INVOKE_STATICs prefix.functionName .
             */
            mv.visitFieldInsn(GETSTATIC, PCN, Naming.CLOSURE_FIELD_NAME, arrow_desc);
        }
    }

    /**
     * @param x
     */
    /*
     * The receiver's trait or object type, whose static arguments precede a call's own in the
     * name of the template that the call names: where the called arrow is a functional
     * method's, and the call gives no static arguments, or fewer than its schema's static
     * parameters, which list the trait's or object's static parameters, then the method's
     * own (functionalMethodWrapper).  A call whose static arguments are its schema's every
     * one names its template by them alone; so does one of no method.  Null where none.
     */
    private TraitType receiverOfTemplate(FunctionalRef x, Type arrow, List<StaticArg> sargs) {
        if (!(arrow instanceof ArrowType)) return null;
        Option<MethodInfo> omi = ((ArrowType) arrow).getMethodInfo();
        if (omi.isNone()) return null;
        if (sargs.size() > 0 && sargs.size() >= schemaStaticParamCount(x)) return null;
        Type self_t = omi.unwrap().getSelfType();
        if (self_t instanceof TraitSelfType)
            self_t = ((TraitSelfType) self_t).getNamed();
        return self_t instanceof TraitType ? (TraitType) self_t : null;
    }

    private static int schemaStaticParamCount(FunctionalRef x) {
        Option<Type> oschema = x.getOverloadingSchema();
        return oschema.isSome() ? oschema.unwrap().getInfo().getStaticParams().size() : 0;
    }

    /* Trait static args, followed by method static args. */
    private List<StaticArg> templateStaticArgs(FunctionalRef x, TraitType receiver, List<StaticArg> sargs) {
        List<StaticArg> new_sargs = Useful.concat(receiver.getArgs(), sargs);
        if (sargs.size() > 0 && new_sargs.size() != schemaStaticParamCount(x))
            throw sayWhat(x, "The receiver's static arguments and the call's own are not the generic method's schema's");
        return new_sargs;
    }

    /*
     * The one reading of the template class that a reference x with static arguments names:
     * its class at the decoration given, the function fn of pkgClass, with the descriptor of
     * the closure field of its instance at the static arguments sargs (a receiver's first,
     * templateStaticArgs), or null for that descriptor where sargs is null.  Where x names an
     * overload set of this component whose principal member at x's number of parameters is
     * generic, the set gives both from its principal member (OverloadSet.templateSchema and
     * templateFieldDesc), as it writes its template; where one generic member alone has that
     * number, x names that member's own template.  Otherwise x names its declaration's own
     * template, at x's overloading schema, or at arrow where x has none or has Any, and the
     * field has x's overloading type, or no descriptor where x has none.
     */
    private Pair<String, String> genericTemplate(FunctionalRef x, String pkgClass, String fn,
                                                 String decoration, List<StaticArg> sargs, Type arrow) {
        IdOrOp n = x.getNames().get(0);
        RewrittenSet named = n.getApiName().isSome() ? null : rewrittenSets.get(n.getText());
        if (named != null) {
            for (int count : parameterCounts(x.getInfo().getExprType().unwrap(null))) {
                OverloadSet set = named.sets.get(count);
                if (set != null && set.templateSchema() != null)
                    return new Pair<String, String>(
                        Naming.genericFunctionPkgClass(pkgClass, fn, decoration, set.templateSchema()),
                        sargs == null ? null : set.templateFieldDesc(sargs));
                OverloadSet.TaggedFunctionName g = named.alone(count);
                if (g != null && !g.getF().staticParameters().isEmpty())
                    return new Pair<String, String>(
                        Naming.genericFunctionPkgClass(NamingCzar.javaPackageClassForApi(g.getA()),
                            NamingCzar.apiAndMethodToMethod(g.getA(), g.getF()), decoration,
                            NamingCzar.makeArrowDescriptor(g.getParameters(), g.getReturnType(), thisApi())),
                        sargs == null ? null
                            : NamingCzar.jvmTypeDesc(arrowAt(g.getF(), sargs), thisApi(), Flatten.Role.FIELD));
            }
        }
        Option<Type> oschema = x.getOverloadingSchema();
        Type schema = arrow;
        if (oschema.isSome()) {
            // Schema should NOT be AnyType, but in at least one case it is
            if (!(oschema.unwrap() instanceof AnyType))
                schema = oschema.unwrap();
        } else {
            System.err.println(NodeUtil.getSpan(x) + ": FunctionalRef " + x + " lacks overloading schema; using "+schema+" sargs "+sargs);
        }
        Option<Type> otype = x.getOverloadingType();
        return new Pair<String, String>(
            Naming.genericFunctionPkgClass(pkgClass, fn, decoration,
                                           NamingCzar.jvmTypeDesc(schema, thisApi(), Flatten.Role.CLASS)),
            sargs == null || otype.isNone() ? null
                : NamingCzar.jvmTypeDesc(otype.unwrap(), thisApi(), Flatten.Role.FIELD));
    }

    /* The numbers of parameters that a declaration of the arrow type t can have: the
       elements of its domain, and one, a parameter of the domain's own type. */
    private static int[] parameterCounts(Type t) {
        if (!(t instanceof ArrowType)) return new int[0];
        Type d = ((ArrowType) t).getDomain();
        return d instanceof TupleType && ((TupleType) d).getVarargs().isNone() ?
            new int[] { ((TupleType) d).getElements().size(), 1 } : new int[] { 1 };
    }

    public void forFunctionalRef(FunctionalRef x) {
        debug("forFunctionalRef ", x);

        /* Arrow, or perhaps an intersection if it is an overloaded function. */
        com.sun.fortress.nodes.ArrowType arrow = (ArrowType) exprType(x);

        List<StaticArg> sargs = x.getStaticArgs();
        /*
         *  This is hacked because of uncertain results
         *  with opr parameters; the args were repeated (why?)
         */
        TraitType trait_self_t = receiverOfTemplate(x, arrow, sargs);
        if (trait_self_t != null)
            sargs = templateStaticArgs(x, trait_self_t, sargs);

        String decoration = NamingCzar.instantiatedGenericDecoration(sargs, thisApi());

        debug("forFunctionalRef ", x, " arrow = ", arrow);

        Pair<String, String> calleeInfo = functionalRefToPackageClassAndMethod(x);

        String pkgClass = calleeInfo.first();
        String theFunction = calleeInfo.second();
        
        /*
         * BEGIN AMAZING HACK.
         * If this is a reference to an Op,
         * and the Op has the same name as an OpArg in sargs,
         * figure out the original 
         */
        
        if (x instanceof OpRef && sargs.size() > 0 && trait_self_t != null) {
            int arg_index = 0;
            for (StaticArg sarg : sargs) {
                if (sarg instanceof OpArg) {
                    OpArg op_sarg = (OpArg) sarg;
                    if (op_sarg.getId().getText().equals(theFunction)) {
                        // this component's trait, or an imported api's
                        TypeConsIndex tst_tci = typeAnalyzer.typeCons(trait_self_t.getName());
                        List<StaticParam> tst_tci_sp = tst_tci.staticParameters();
                        StaticParam sps = tst_tci_sp.get(arg_index);
                        theFunction = sps.getName().getText();
                        break;
                    }
                }
                arg_index++;
            }
        }

        /*
         * END AMAZING HACK.
         */
        
        if (decoration.length() > 0) {
            pkgClass = genericTemplate(x, pkgClass, theFunction, decoration, null, arrow).first();
            theFunction = Naming.APPLIED_METHOD;
        }

        List<Expr> assumptionArgs = callArgsForAssumption;
        callArgsForAssumption = null;
        /* A varargs declaration's call of the dispatch method at its number of arguments. */
        Type callArrow = arrow;
        if (varargsDispatchDomain != null) {
            callArrow = NodeFactory.makeArrowType(NodeUtil.getSpan(arrow), varargsDispatchDomain, arrow.getRange());
            varargsDispatchDomain = null;
        }
        if (assumptionArgs == null ||
            !assumedArgumentsCall(x, arrow, pkgClass, theFunction, assumptionArgs, decoration.length() > 0))
            callStaticSingleOrOverloaded(x, callArrow, pkgClass, theFunction);
        if (arrow.getRange() instanceof BottomType) {
            infiniteLoop(); // prevent bottoms from reaching other code and generating verify errors.
        }
    }

    private void infiniteLoop() {
        castToBottom(mv);
    }
    
    static public void castToBottom(MethodVisitor mv) {
        // better to push null, then throw it.
        org.objectweb.asm.Label loop = new org.objectweb.asm.Label();
        mv.visitLabel(loop);
        mv.visitJumpInsn(GOTO, loop);        
    }
    /**
     * @param x
     * @return
     */
    private Pair<String, String> functionalRefToPackageClassAndMethod(
            FunctionalRef x) {
        List<IdOrOp> names = x.getNames();

        if ( names.size() != 1) {
            throw sayWhat(x,"Non-unique overloading after rewrite " + x);
        }

        IdOrOp n = names.get(0);

        if (n.getText().contains(Naming.FOREIGN_TAG))
            return idToPackageClassAndName(n);

        Option<APIName> oapi = n.getApiName();
        if (oapi.isSome()) {
            APIName a = oapi.unwrap();
            ApiIndex ai = env.apis().get(a);
            Relation<IdOrOpOrAnonymousName, Function> fns = ai.functions();
            Set<Function> s = fns.matchFirst(NodeFactory.makeLocalIdOrOp(n));
            if (s.size() != 0) {
                IdOrOp nn = NodeFactory.makeIdOrOp(a, x.getOriginalName());
                Pair<String, String> trial = idToPackageClassAndName(nn);
                //Pair<String, String> rval = idToPackageClassAndName(n);
//                if (! (trial.first().equals(rval.first()) &&
//                       trial.second().equals(rval.second()))) {
//                    System.err.println("Substitute " +
//                            trial.first()+"."+trial.second()+" for "+
//                            rval.first()+"."+rval.second());
//                }
                return trial;

            } else {
                Pair<String, String> rval = idToPackageClassAndName(n);
                return rval;

            }

        } else {
            Relation<IdOrOpOrAnonymousName, Function> fns = ci.functions();
            Set<Function> s = fns.matchFirst(n);
            if (s.size() == 1) {
                IdOrOp nn = x.getOriginalName();
                Pair<String, String> trial = idToPackageClassAndName(nn);
                //Pair<String, String> rval = idToPackageClassAndName(n);
//                if (!(trial.first().equals(rval.first()) && trial.second()
//                        .equals(rval.second()))) {
//                    System.err.println("Substitute " + trial.first() + "."
//                            + trial.second() + " for " + rval.first() + "."
//                            + rval.second());
//                }
                return trial;
            } else {
                //IdOrOp nn = x.getOriginalName();
                //Pair<String, String> trial = idToPackageClassAndName(nn);
                Pair<String, String> rval = idToPackageClassAndName(n);
                return rval;
            }

        }
        // return idToPackageClassAndName(n); // names.get(0));
    }

    private Pair<String, String> idToPackageClassAndName(IdOrOp fnName) {
        return NamingCzar.idToPackageClassAndName(fnName, thisApi());
    }
    public void forIf(If x) {
        Debug.debug( Debug.Type.CODEGEN, 1,"forIf ", x);
        List<IfClause> clauses = x.getClauses();
        //Option<Block> elseClause = x.getElseClause();
        // The conditional's type, at which each arm leaves its value: an arm that
        // is self, where that type is below self's trait, is cast to it, so that
        // the arms join at one class.
        Type joined = x.getInfo().getExprType().unwrap(null);

        org.objectweb.asm.Label done = new org.objectweb.asm.Label();
        org.objectweb.asm.Label falseBranch = new org.objectweb.asm.Label();
        for (IfClause ifclause : clauses) {

            GeneratorClause cond = ifclause.getTestClause();

            if (!cond.getBind().isEmpty())
                throw sayWhat(x, "Undesugared generalized if expression.");

            // emit code for condition and to check resulting boolean
            Expr testExpr = cond.getInit();
            debug( "about to accept ", testExpr, " of class ", testExpr.getClass());
            testExpr.accept(this);
            addLineNumberInfo(x);
            mv.visitMethodInsn(INVOKEVIRTUAL,
                               NamingCzar.internalFortressBoolean, "getValue",
                               Naming.makeMethodDesc("", NamingCzar.descBoolean));
            mv.visitJumpInsn(IFEQ, falseBranch);

            // emit code for condition true
            ifclause.getBody().accept(this);
            castToTypeBelow(ifclause.getBody(), joined);
            mv.visitJumpInsn(GOTO, done);

            // control goes to following label if condition false (and we continue tests)
            mv.visitLabel(falseBranch);
            falseBranch = new org.objectweb.asm.Label();
        }
        Option<Block> maybe_else = x.getElseClause();
        if (maybe_else.isSome()) {
            maybe_else.unwrap().accept(this);
            castToTypeBelow(maybe_else.unwrap(), joined);
        } else {
            pushVoid();
        }
        mv.visitLabel(done);
    }

    public void forImportNames(ImportNames x) {
        // No longer need to set up alias table; rely on ForeignJava exclusively instead.
    }

    /**
     * The library number type at which the coercion desugarer typed a numeral
     * (CoercionDesugarer.foldsTo), or "" for a numeral of its own type.
     */
    private static String numeralTarget(Expr x) {
        Option<Type> t = x.getInfo().getExprType();
        if (t.isSome() && t.unwrap() instanceof TraitType) {
            TraitType tt = (TraitType) t.unwrap();
            if (tt.getArgs().isEmpty()) return tt.getName().getText();
        }
        return "";
    }

    /**
     * The double nearest the rational n/d, d positive, by one rounding, to
     * nearest even, a subnormal one included.
     */
    static double roundToDouble(BigInteger n, BigInteger d) {
        if (n.signum() == 0) return 0.0;
        BigInteger m = n.abs();
        int u = ulpExponent(m, d, 53, -1074);
        double v = Math.scalb((double) roundedSignificand(m, d, u), u);
        return n.signum() < 0 ? -v : v;
    }

    /** The float nearest the rational n/d, d positive, by one rounding, as roundToDouble. */
    static float roundToFloat(BigInteger n, BigInteger d) {
        if (n.signum() == 0) return 0.0f;
        BigInteger m = n.abs();
        int u = ulpExponent(m, d, 24, -149);
        float v = Math.scalb((float) roundedSignificand(m, d, u), u);
        return n.signum() < 0 ? -v : v;
    }

    /**
     * The exponent of the unit in the last place of m/d, m and d positive, at
     * the given precision in bits, and at least the least subnormal's.
     */
    private static int ulpExponent(BigInteger m, BigInteger d, int precision, int least) {
        int e = m.bitLength() - d.bitLength();
        if (e >= 0 ? m.compareTo(d.shiftLeft(e)) < 0 : m.shiftLeft(-e).compareTo(d) < 0) e--;
        return Math.max(e - (precision - 1), least);
    }

    /** m/d over 2^u, rounded to the nearest integer, ties to even, from a guard bit and a sticky bit. */
    private static long roundedSignificand(BigInteger m, BigInteger d, int u) {
        int s = 2 - u;
        BigInteger[] qr = (s >= 0 ? m.shiftLeft(s) : m).divideAndRemainder(s >= 0 ? d : d.shiftLeft(-s));
        long q = qr[0].longValue() | (qr[1].signum() == 0 ? 0 : 1);
        long r = q >> 2, rest = q & 3;
        return (rest > 2 || (rest == 2 && (r & 1) == 1)) ? r + 1 : r;
    }

    public void forIntLiteralExpr(IntLiteralExpr x) {
        debug("forIntLiteral ", x);
        BigInteger bi = x.getIntVal();
        String typed = numeralTarget(x);
        String intCarried = typed.equals("ZZ32") ? NamingCzar.internalFortressZZ32
                          : typed.equals("NN32") ? NamingCzar.internalFortressNN32
                          : typed.equals("ZZ8") ? NamingCzar.internalFortressZZ8
                          : typed.equals("ZZ16") ? NamingCzar.internalFortressZZ16
                          : typed.equals("NN8") ? NamingCzar.internalFortressNN8
                          : typed.equals("NN16") ? NamingCzar.internalFortressNN16 : null;
        if (intCarried != null) {
            addLineNumberInfo(x);
            pushInteger(bi.intValue());
            mv.visitMethodInsn(INVOKESTATIC, intCarried, NamingCzar.make,
                               Naming.makeMethodDesc(NamingCzar.descInt, Naming.internalToDesc(intCarried)));
            return;
        }
        if (typed.equals("ZZ64") || typed.equals("NN64")) {
            boolean zz = typed.equals("ZZ64");
            addLineNumberInfo(x);
            mv.visitLdcInsn(Long.valueOf(bi.longValue()));
            mv.visitMethodInsn(INVOKESTATIC, zz ? NamingCzar.internalFortressZZ64 : NamingCzar.internalFortressNN64, NamingCzar.make,
                               Naming.makeMethodDesc(NamingCzar.descLong, zz ? NamingCzar.descFortressZZ64 : NamingCzar.descFortressNN64));
            return;
        }
        if (typed.equals("ZZ")) {
            addLineNumberInfo(x);
            mv.visitLdcInsn(bi.toString());
            mv.visitMethodInsn(INVOKESTATIC, NamingCzar.internalFortressZZ, NamingCzar.make,
                               Naming.makeMethodDesc(NamingCzar.descString, NamingCzar.descFortressZZ));
            return;
        }
        if (typed.equals("RR64")) {
            addLineNumberInfo(x);
            mv.visitLdcInsn(Double.valueOf(roundToDouble(bi, BigInteger.ONE)));
            mv.visitMethodInsn(INVOKESTATIC, NamingCzar.internalFortressRR64, NamingCzar.make,
                               Naming.makeMethodDesc(NamingCzar.descDouble, NamingCzar.descFortressRR64));
            return;
        }
        if (typed.equals("RR32")) {
            addLineNumberInfo(x);
            mv.visitLdcInsn(Float.valueOf(roundToFloat(bi, BigInteger.ONE)));
            mv.visitMethodInsn(INVOKESTATIC, NamingCzar.internalFortressRR32, NamingCzar.make,
                               Naming.makeMethodDesc(NamingCzar.descFloat, NamingCzar.descFortressRR32));
            return;
        }
        // No numeral value exists at run time: a numeral that no place typed is
        // its default, a ZZ32, or a ZZ64 or ZZ by its value.
        String byDefault = Naming.integerDefault(bi);
        addLineNumberInfo(x);
        if (byDefault.equals("ZZ32")) {
            pushInteger(bi.intValue());
            mv.visitMethodInsn(INVOKESTATIC, NamingCzar.internalFortressZZ32, NamingCzar.make,
                               Naming.makeMethodDesc(NamingCzar.descInt, NamingCzar.descFortressZZ32));
        } else if (byDefault.equals("ZZ64")) {
            mv.visitLdcInsn(Long.valueOf(bi.longValue()));
            mv.visitMethodInsn(INVOKESTATIC, NamingCzar.internalFortressZZ64, NamingCzar.make,
                               Naming.makeMethodDesc(NamingCzar.descLong, NamingCzar.descFortressZZ64));
        } else {
            mv.visitLdcInsn(bi.toString());
            mv.visitMethodInsn(INVOKESTATIC, NamingCzar.internalFortressZZ, NamingCzar.make,
                               Naming.makeMethodDesc(NamingCzar.descString, NamingCzar.descFortressZZ));
        }
    }

    public void forBooleanLiteralExpr(BooleanLiteralExpr x) {
    	debug("forBooleanLiteralExpr ",x);
    	int b = x.getBooleanVal();
    	addLineNumberInfo(x);
    	if (b == 0) 
    		mv.visitInsn(ICONST_0);
    	else
    		mv.visitInsn(ICONST_1);	
    	addLineNumberInfo(x);
        mv.visitMethodInsn(INVOKESTATIC,
                NamingCzar.internalFortressBoolean, NamingCzar.make,
                Naming.makeMethodDesc(NamingCzar.descBoolean,
                                          NamingCzar.descFortressBoolean));    	
    }
    	
    /**
     * How the scope of a mutable local uses it: whether a closure, a local function or a task
     * that the scope makes names it, so that another thread or a later call can reach its cell
     * (element 0), and whether an atomic block of the scope names it (element 1).  A name that
     * the free-variable analysis cannot answer for counts as named.
     */
    private boolean[] mutableLocalUses(IdOrOp name, Node scope) {
        final String text = name.getText();
        final boolean[] uses = new boolean[2];
        scope.accept(new com.sun.fortress.nodes.NodeDepthFirstVisitor_void() {
            private boolean names(Node n) {
                BASet<IdOrOp> free = fv.freeVars(n);
                if (free == null) return true;
                for (IdOrOp v : free)
                    if (v.getText().equals(text)) return true;
                return false;
            }
            @Override public void defaultDoFirst(Node n) {
                if (n instanceof ASTNode && pa.worthParallelizing((ASTNode) n) && names(n))
                    uses[0] = true;
            }
            @Override public void forFnExpr(FnExpr x) {
                if (names(x.getBody())) uses[0] = true;
            }
            @Override public void forFnDecl(FnDecl x) {
                if (x.getBody().isNone() || names(x.getBody().unwrap())) uses[0] = true;
            }
            @Override public void forDo(Do x) {
                if (x.getFronts().size() > 1 && names(x)) uses[0] = true;
                super.forDo(x);
            }
            @Override public void forBlock(Block x) {
                if (x.isAtomicBlock() && names(x)) uses[1] = true;
                super.forBlock(x);
            }
            @Override public void forAtomicExpr(com.sun.fortress.nodes.AtomicExpr x) {
                if (names(x)) uses[1] = true;
                super.forAtomicExpr(x);
            }
        });
        return uses;
    }

    public void forLocalVarDecl(LocalVarDecl d) {
        debug("forLocalVarDecl", d);

        List<LValue> lhs = d.getLhs();
        int n = lhs.size();
        List<VarCodeGen> vcgs = new ArrayList(n);
        List<Type> lhs_types = new ArrayList(n);
        for (LValue v : lhs) {
            if (!v.getIdType().isSome()) {
                throw sayWhat(d, "Variable being bound lacks type information!");
            }

            // Introduce variable
            Type ty = (Type)v.getIdType().unwrap();
            VarCodeGen vcg;
            if (v.isMutable()) {
                boolean[] uses = mutableLocalUses(v.getName(), d.getBody());
                vcg = new VarCodeGen.LocalMutableVar(v.getName(), ty, this, thisApi(), uses[0], uses[1]);
            } else {
                vcg = new VarCodeGen.LocalVar(v.getName(), ty, this);
            }
            vcgs.add(vcg);
            lhs_types.add(ty);
        }
        
        Type lhs_type = lhs_types.size() == 1 ? lhs_types.get(0) : NodeFactory.makeTupleType(lhs_types);

        // Compute rhs
        List<Expr> rhss = null;
        Expr rhs = d.getRhs().unwrap();
        if (n==1) {
            rhss = Collections.singletonList(rhs);
        } else if (rhs instanceof TupleExpr) {
            if (!((TupleExpr)rhs).getVarargs().isSome() &&
                    ((TupleExpr)rhs).getKeywords().isEmpty() ) {
                if (((TupleExpr)rhs).getExprs().size() == n)
                    rhss = ((TupleExpr)rhs).getExprs();
                else
                    rhss = null;
            } else {
                throw sayWhat(d, "Can't yet generate multiple-variable bindings if rhs is varargs or has keywords.");
            }
        } else {
            // Binding one (assumed to be tuple type) to many
            rhss = null;
        }

        if (rhss == null) {
            TupleType rhs_type = (TupleType) rhs.getInfo().getExprType().unwrap();
            String rhs_type_desc = NamingCzar.makeTupleDescriptor(rhs_type, thisApi(), false);
            String[] rhs_element_type_descs = NamingCzar.makeTupleElementDescriptors(rhs_type, thisApi());
            // Assignment of tuple, to multiple left hand side varibles.
            // Serially pick the pieces out of the tuple.
            rhs.accept(this);
            // Tuple is TOS
            for (int i = 0; i < n; i++) {
                // dup tuple (always, ensure swap will work).
                mv.visitInsn(DUP);

                VarCodeGen vcg = vcgs.get(i);
                /* swap dup'd tuple to TOS -- note assumption that prepareAssignValue pushes 
                 * either zero or one item on stack.
                 */
                mv.visitInsn(SWAP);
                // extract i'th member from tuple.
                mv.visitMethodInsn(INVOKEINTERFACE, rhs_type_desc, InstantiatingClassloader.TUPLE_TYPED_ELT_PFX+(Naming.TUPLE_ORIGIN+i), "()" + Naming.internalToDesc(rhs_element_type_descs[i]));
                castTupleElement(rhs_type.getElements().get(i), vcg.fortressType);
                vcg.assignValue(mv);
            }
            // discard tuple from TOS
            mv.visitInsn(POP);

        } else if (pa.worthParallelizing(rhs)) {
            forExprsParallel(rhss, lhs_type, vcgs);
        } else {
            forExprsSerial(rhss, lhs_type, vcgs);
        }

        // A variable's scope is the rest of its block, the declaration's body:
        // it joins the environment of the body only, not its own initializer,
        // so that a task of the right-hand side does not read its slot before
        // it is set, nor a closure or task after the enclosing block, such as
        // an if arm, read its slot once the block has left it.
        CodeGen cg = new CodeGen(this);
        for (VarCodeGen vcg : vcgs) cg.addLocalVar(vcg);

        cg.doStatements(d.getBody().getExprs());
        // Dispose of bindings now that we're done
        // Do this in reverse order of creation.
        for (int i = n-1; i >= 0; i--) {
            vcgs.get(i).outOfScope(mv);
        }
    }

    // forObjectDecl just generates top-level bindings for functional
    // methods of object decls.  All the remaining work (of actually
    // generating the object class) is done by forObjectDeclPrePass.
    public void forObjectDecl(ObjectDecl x) {
        TraitTypeHeader header = x.getHeader();
        emittingFunctionalMethodWrappers = true;

        // TODO trim and/or consolidate this boilerplate around sparams_part
        List<StaticParam> original_static_params = header.getStaticParams();
        
        String sparams_part = NamingCzar.genericDecoration(original_static_params, null, thisApi());

        Id classId = NodeUtil.getName(x);
        String classFile =
            NamingCzar.jvmClassForToplevelTypeDecl(classId,
                    sparams_part,
                    packageAndClassName);

//        String classFile = NamingCzar.makeInnerClassName(packageAndClassName,
//                                                         NamingCzar.idToString(NodeUtil.getName(x)));
        debug("forObjectDecl ",x," classFile = ", classFile);
        traitOrObjectName = classFile;
        currentTraitObjectDecl = x;
        dumpTraitDecls(header.getDecls());
        emitOrphanedFunctionalMethods(classId);
        currentTraitObjectDecl = null;
        emittingFunctionalMethodWrappers = false;
        traitOrObjectName = null;
    }


    /**
     * @param for_class_id
     */
    private void emitOrphanedFunctionalMethods(Id for_class_id) {
        /* In the order of their names, then of the declarations' lines and columns, then as
         * they print: the set iterates in the order of the identity hashes, so that two
         * compiles wrote the component class's methods for an object's two orphans in two
         * orders. */
        List<FunctionalMethod> orphans =
            new ArrayList<FunctionalMethod>(orphanedFunctionalMethods.getEmptyIfMissing(for_class_id));
        Collections.sort(orphans, new Comparator<FunctionalMethod>() {
            public int compare(FunctionalMethod a, FunctionalMethod b) {
                int c = a.name().getText().compareTo(b.name().getText());
                if (c == 0) c = Integer.compare(a.getSpan().getBegin().getLine(), b.getSpan().getBegin().getLine());
                if (c == 0) c = Integer.compare(a.getSpan().getBegin().column(), b.getSpan().getBegin().column());
                if (c == 0) c = a.toString().compareTo(b.toString());
                return c;
            }
        });
        for (FunctionalMethod ofm : orphans) {
            if (refusals.isEmpty()) System.err.println("Orphaned functional method, trait " + for_class_id + ", fmethod " + ofm);
            FnDecl x = ofm.ast();
            int selfIndex = ofm.selfPosition();
            List<StaticParam> sparams = ofm.staticParameters(); // what about trait static parameters??
            IdOrOp name = ofm.name();
            BaseType bt = ((TraitSelfType)(x.getHeader().getParams().get(selfIndex).getIdType().unwrap())).getNamed();
            
            FnHeader header = x.getHeader();
            List<Param> params = header.getParams();
            com.sun.fortress.nodes.Type returnType = header.getReturnType()
                    .unwrap();
            com.sun.fortress.nodes.Type paramType = NodeUtil.getParamType(x);
            String sig = NamingCzar.jvmSignatureFor(paramType,
                    returnType, component.getName());

            
            String mname = nonCollidingSingleName(name, sig);

            String invoked_class_name =
                NamingCzar.jvmClassForToplevelTypeDecl(for_class_id,
                        "", // no generics just yet
                        packageAndClassName);

            String invoked_method_name = Naming.fmDottedName(singleName(name), selfIndex);

            
            functionalForwardingMethod(cw, mname, sig,
                    invoked_class_name, invoked_method_name, selfIndex, params.size(), inATrait);
        }
    }

    // forObjectDeclPrePass actually generates the class corresponding
    // to the given ObjectDecl.
    public void forObjectDeclPrePass(ObjectDecl x) {
        debug("Begin forObjectDeclPrePass for ", x);
        TraitTypeHeader header = x.getHeader();
        List<TraitTypeWhere> extendsC = header.getExtendsClause();

        boolean canCompile =
            // x.getParams().isNone() &&             // no parameters
            // header.getStaticParams().isEmpty() && // no static parameter
            header.getThrowsClause().isNone() &&  // no throws clause
            header.getContract().isNone() &&      // no contract
            //            header.getDecls().isEmpty() &&        // no members
            Modifiers.ObjectMod.containsAll(header.getMods())
            // ( extendsC.size() <= 1 ); // 0 or 1 super trait
            ;

        if ( !canCompile ) throw sayWhat(x);

        // Map<String, String> xlation = new HashMap<String, String>();
        List<String> splist = new ArrayList<String>();
        final List<StaticParam> original_static_params = header.getStaticParams();
        Option<List<Param>> original_params = NodeUtil.getParams(x);
        
        Naming.XlationData xldata = 
            xlationData(Naming.OBJECT_GENERIC_TAG);
        
        boolean savedInAnObject = inAnObject;
        inAnObject = true;
        Id classId = NodeUtil.getName(x);

        final ClassNameBundle cnb = new_ClassNameBundle(classId, original_static_params, xldata);

        String erasedSuperI = (EMIT_ERASED_GENERICS && cnb.isGeneric) ?
                cnb.stemClassName : "";
        String [] superInterfaces =
            NamingCzar.extendsClauseToInterfaces(extendsC, component.getName(), erasedSuperI);

        if (EMIT_ERASED_GENERICS && cnb.isGeneric) {
            emitErasedClassFor(cnb, (TraitObjectDecl) x);
        }

        String abstractSuperclass;
        /* A built-in number object's class extends its payload class, which holds the value;
           it is no singleton, and it takes its traits' bodies by forwarders. */
        final String[] payload = NamingCzar.payloadFor(classId.getText(), thisApi());
        String savedPayloadObject = payloadObjectSuper;
        payloadObjectSuper = payload == null ? null : payload[0];
        if (payload != null) {
            abstractSuperclass = payload[0];
        } else if (superInterfaces.length > 0) {
            abstractSuperclass = superInterfaces[0] + NamingCzar.springBoard;
        } else {
            abstractSuperclass = NamingCzar.internalObject;
        }
        
        traitOrObjectName = cnb.className;
        debug("forObjectDeclPrePass ",x," classFile = ", traitOrObjectName);

        boolean isSingletonObject = NodeUtil.getParams(x).isNone() && payload == null;
        List<Param> params;
        if (payload != null) {
            params = Collections.<Param>emptyList();
        } else if (!isSingletonObject) {
            params = NodeUtil.getParams(x).unwrap();				//TUPLE CONSTRUCTOR PROBLEM
            String init_sig = NamingCzar.jvmSignatureFor(params, "V", thisApi());

             // Generate the factory method
            String sig = NamingCzar.jvmSignatureFor(params, cnb.classDesc, thisApi());

            String mname ;

            CodeGen cg = this;
            String PCN = null;
            String PCNOuter = null;
            
            ArrayList<InitializedStaticField> isf_list = new ArrayList<InitializedStaticField>();           

            if (cnb.isGeneric) {
                ArrowType at =
                    FnNameInfo.typeAndParamsToArrow(NodeUtil.getSpan(x),
                            NodeFactory.makeTraitType(classId,
                                    STypesUtil.staticParamsToArgs(original_static_params)),
                                    original_params.unwrap());
                String generic_arrow_type = NamingCzar.jvmTypeDesc(at, thisApi(), Flatten.Role.CLASS);
                

                PCNforClosure pair = nonCollidingClosureName(generic_arrow_type, Naming.NO_SELF, (IdOrOp) x.getHeader().getName(),
                        original_static_params, this.packageAndClassName);
                
                PCN = pair.PCN;
                PCNOuter = pair.PCNOuter;
                xldata = pair.xldata;

                cg = new CodeGen(this);
                cg.cw = new CodeGenClassWriter(ClassWriter.COMPUTE_FRAMES, cw);

                // This creates the closure bits
                // The name is disambiguated by the class in which it appears.
                mname = InstantiatingClassloader.closureClassPrefix(PCN, cg.cw, PCN, sig, null, isf_list);
            } else {
                mname = nonCollidingSingleName(x.getHeader().getName(), sig);
            }

            CodeGenClassWriter cw = cg.cw;
            CodeGenMethodVisitor mv = cw.visitCGMethod(ACC_STATIC + ACC_PUBLIC,
                    mname,
                    sig,
                    null,
                    null);

            mv.visitTypeInsn(NEW, cnb.className);
            mv.visitInsn(DUP);

            // iterate, pushing parameters, beginning at zero.
           // TODO actually handle N>0 parameters.

            /* The factory's JVM parameters are its descriptor's: one tuple parameter spread
               into its elements (Flatten). */
            int numParams = Flatten.parameterCount(sig);
            for (int stack_offset = 0; stack_offset < numParams; stack_offset++) {
                // when we unbox, this will be type-dependent
                mv.visitVarInsn(ALOAD, stack_offset);
            }

            mv.visitMethodInsn(INVOKESPECIAL, cnb.className, "<init>", init_sig);
            mv.visitInsn(ARETURN);
            mv.visitMaxs(Naming.ignoredMaxsParameter, Naming.ignoredMaxsParameter);
            mv.visitEnd();

            if (cnb.isGeneric) {
                InstantiatingClassloader.optionalStaticsAndClassInitForTO(isf_list, cg.cw);

                cg.cw.dumpClass(PCNOuter, xldata);
            }


        } else { // singleton
            params = Collections.<Param>emptyList();
        }

        CodeGenClassWriter prev = cw;

        /* Yuck, ought to allocate a new codegen here. */
        
        initializedStaticFields_TO = new ArrayList<InitializedStaticField>();
        
        cw = new CodeGenClassWriter(ClassWriter.COMPUTE_FRAMES, cw);
        cw.visitSource(NodeUtil.getSpan(x).begin.getFileName(), null);

        // Until we resolve the directory hierarchy problem.
        //            cw.visit( V1_5, ACC_PUBLIC + ACC_SUPER+ ACC_FINAL,
        //                      classFile, null, NamingCzar.internalObject, new String[] { parent });
        String [] classInterfaces = superInterfaces;
        if (header.getMods().isValue()) {
            classInterfaces = java.util.Arrays.copyOf(superInterfaces, superInterfaces.length + 1);
            classInterfaces[superInterfaces.length] = org.objectweb.asm.Type.getInternalName(
                com.sun.fortress.compiler.runtimeValues.ValueObjectMark.class);
        }
        cw.visit( InstantiatingClassloader.JVM_BYTECODE_VERSION, ACC_PUBLIC + ACC_SUPER + ACC_FINAL,
                cnb.className, null, abstractSuperclass, classInterfaces);

        if (payload != null) {
            // The factory make(payload) and the constructor that passes the payload up.
            String payloadDesc = Naming.internalToDesc(payload[0]);
            CodeGenMethodVisitor fmv = cw.visitCGMethod(ACC_STATIC + ACC_PUBLIC, "make",
                    "(" + payload[1] + ")" + payloadDesc, null, null);
            fmv.visitCode();
            fmv.visitTypeInsn(NEW, cnb.className);
            fmv.visitInsn(DUP);
            fmv.visitVarInsn(payloadLoadOpcode(payload[1]), 0);
            fmv.visitMethodInsn(INVOKESPECIAL, cnb.className, "<init>", "(" + payload[1] + ")V");
            fmv.visitInsn(ARETURN);
            fmv.visitMaxs(Naming.ignoredMaxsParameter, Naming.ignoredMaxsParameter);
            fmv.visitEnd();
            CodeGenMethodVisitor imv = cw.visitCGMethod(ACC_PUBLIC, "<init>", "(" + payload[1] + ")V", null, null);
            imv.visitCode();
            imv.visitVarInsn(ALOAD, 0);
            imv.visitVarInsn(payloadLoadOpcode(payload[1]), 1);
            imv.visitMethodInsn(INVOKESPECIAL, payload[0], "<init>", "(" + payload[1] + ")V");
            imv.visitInsn(RETURN);
            imv.visitMaxs(Naming.ignoredMaxsParameter, Naming.ignoredMaxsParameter);
            imv.visitEnd();
        }

        if (isSingletonObject) {
            
            initializedStaticFields_TO.add(new InitializedStaticField() {

                @Override
                public void forClinit(MethodVisitor imv) {
                    imv.visitTypeInsn(NEW, cnb.className);
                    imv.visitInsn(DUP);
                    imv.visitMethodInsn(INVOKESPECIAL, cnb.className,
                            "<init>", Naming.voidToVoid);
                    imv.visitFieldInsn(PUTSTATIC, cnb.className,
                            NamingCzar.SINGLETON_FIELD_NAME, cnb.classDesc);                    
                }

                @Override
                public String asmName() {
                    return NamingCzar.SINGLETON_FIELD_NAME;
                }

                @Override
                public String asmSignature() {
                    return cnb.classDesc;
                }
           
            });
            
            
            /* Used to pass splist to the static-parametered form
             * but it was always empty.  Tests work like that.
             * Bit of a WTF, keep an eye on this.
             * Repurpose splist (non-null) for the computation and
             * caching of RTTI, which also goes in a static.
             */
            addStaticVar(new VarCodeGen.StaticBinding(
                    classId, NodeFactory.makeTraitType(classId),
                    cnb.stemClassName,
                    NamingCzar.SINGLETON_FIELD_NAME, cnb.classDesc));
            
//            // Singleton; generate field in class to hold sole instance.
//            cw.visitField(ACC_PUBLIC + ACC_STATIC + ACC_FINAL,
//                          NamingCzar.SINGLETON_FIELD_NAME, cnb.classDesc,
//                          null /* for non-generic */, null /* instance has no value */);
        }
    	
        currentTraitObjectDecl = x;
        //create CodeGen for init method
        // has different set of parameter variables in scope
        CodeGen initCodeGen = payload != null ? new CodeGen(this) : initializeInitMethod(params);
        
        initCodeGen.initializedInstanceFields_O = new ArrayList<InitializedInstanceField>();
//        List<Binding> fieldsForEnv = new ArrayList<Binding>();
        initCodeGen.instanceFields = new InstanceFields();

        
        BATree<String, VarCodeGen> savedLexEnv = lexEnv.copy();
        
        // for each parameter
        // 1) add field to the class
        // 2) add field along with initializer to list of instance fields to put in the constructor
        // 3) add parameter to local scope of init method
        // 4) add field to scope for use in methods
        for (int i = 0; i < params.size(); i++) {
        	Param p = params.get(i);
        	
        	String paramName = p.getName().getText();
   		   	Type paramType = (Type)p.getIdType().unwrap();
   		   	Id id = NodeFactory.makeId(NodeUtil.getSpan(p.getName()), paramName);
   		   	// A var value parameter is kept in a cell, as a top-level var is, so that a
   		   	// transaction tracks it: the object's field holds the cell and is written once.
   		   	boolean inCell = NodeUtil.isMutable(p);
   		   	String typeDesc = inCell ? NamingCzar.descFortressMutableFValueInternal
   		   	                         : NamingCzar.jvmTypeDesc(paramType, thisApi(), Flatten.Role.FIELD);
   		   	VarCodeGen.MutableFieldVar cellVcg = !inCell ? null :
   		   	    new VarCodeGen.MutableFieldVar(id, paramType, cnb.className, paramName, thisApi());
   		   	VarCodeGen vcg = inCell ? cellVcg : new VarCodeGen.FieldVar(id,
               paramType,
               cnb.className,
               paramName,
               typeDesc);
   		   	
   		   	//1) add field to class
   		   	cw.visitField(
               ACC_PUBLIC + ACC_FINAL,
               paramName, typeDesc,
               null /* for non-generic */, null /* instance has no value */);
   		   	
   		   	//2) add field with initializer as a refernce to the parameter
   		   	initCodeGen.instanceFields.put(inCell ? cellVcg.firstWrite() : vcg, ExprFactory.makeVarRef(id));
   		   	
   		   	//3) add param to scope for init method only
   		   	initCodeGen.addStaticVar(new VarCodeGen.ParamVar(id, paramType, initCodeGen));
   		   	
   		   	//4) add field to scope for method codegen
   		   	addStaticVar(vcg);
        }   
        
        // find declared fields in the list of decls and
        // 1) add field to the class
        // 2) add field along with initializer to list of instance fields to put in the constructor
        // 3) add field to scope for use in methods
        // 4) add field to scope for the initializers of the fields after it, read from the
        //    object being built, which the constructor fills in the fields' order
        //    (Specification/basic/objects.tex, section "Field Declarations")
        for (Decl d : header.getDecls()) {
            if (d instanceof VarDecl) {
         	   // A var field is kept in a cell, as a var value parameter is; any other field
         	   // holds its value, and is written only by the constructor.
               final VarDecl vd = (VarDecl) d;
               final CodeGen cg = this;
         	   int numDecls = vd.getLhs().size();
               // A tuple binding whose right side is no tuple expression of as many elements
               // evaluates its right side once, and each field takes its element of the value,
               // as each variable of such a local binding does (forLocalVarDecl).
               Expr wholeInit = vd.getInit().isSome() ? vd.getInit().unwrap() : null;
               List<VarCodeGen> tupleFields =
                   numDecls != 1 && wholeInit != null &&
                   !(wholeInit instanceof TupleExpr && ((TupleExpr) wholeInit).getExprs().size() == numDecls)
                   ? new ArrayList<VarCodeGen>() : null;
               for(int i = 0; i < numDecls; i++) {
         		   LValue l = vd.getLhs().get(i);
         		   String fieldName = l.getName().getText();
         		   Type fieldType = (Type)l.getIdType().unwrap();
         		   Id id = NodeFactory.makeId(NodeUtil.getSpan(l.getName()), fieldName);
         		   boolean inCell = l.isMutable();
         		   String typeDesc = inCell ? NamingCzar.descFortressMutableFValueInternal
         		                            : NamingCzar.jvmTypeDesc(fieldType, thisApi(), Flatten.Role.FIELD);
         		   VarCodeGen.MutableFieldVar cellVcg = !inCell ? null :
         		       new VarCodeGen.MutableFieldVar(id, fieldType, cnb.className, fieldName, thisApi());
         		   VarCodeGen fieldVcg = inCell ? cellVcg : new VarCodeGen.FieldVar(id,
                         fieldType,
                         cnb.className,
                         fieldName,
                         typeDesc);
        		   
         		   //1) add field to class
         		   cw.visitField(
         	             inCell ? ACC_PUBLIC + ACC_FINAL : ACC_PUBLIC,
         	             fieldName, typeDesc,
         	             null /* for non-generic */, null /* instance has no value */);
         		   
         		   //2) set up initializer
         		   if (vd.getInit().isNone()) sayWhat(vd, "no initializer for declared field(s)");
         		   Expr init = vd.getInit().unwrap();
         		   
         		   if (tupleFields != null) {
         			   tupleFields.add(inCell ? cellVcg.firstWrite() : fieldVcg);
         		   } else {
         			   if (numDecls != 1 && init instanceof TupleExpr)
         				   init = ((TupleExpr)init).getExprs().get(i);
         			   initCodeGen.instanceFields.put(inCell ? cellVcg.firstWrite() : fieldVcg, init);
         		   }

         		   //3) add field to scope for method codegen
         		   addStaticVar(fieldVcg);

         		   //4) add field to scope for the later fields' initializers
         		   initCodeGen.addStaticVar(fieldVcg);
                }
               if (tupleFields != null)
                   initCodeGen.instanceFields.put(
                       initCodeGen.new TupleBindingFields(tupleFields, (TupleType) wholeInit.getInfo().getExprType().unwrap()),
                       wholeInit);
            }
         }
        
            
        debug("Dump overloaded method chaining for ", x);
        /* The bridges from inherited declarations and the dispatch methods among them, each
         * where the object's own methods leave its name and descriptor free (CodeGenClassWriter). */
        cw.startBridges();
        Map<IdOrOpOrAnonymousName, MultiMap<Integer, Functional>> overloads = dumpOverloadedMethodChaining(superInterfaces, false);
        if (OVERLOADED_METHODS)
            typeLevelOverloadedNamesAndSigs =
                generateTopLevelOverloads(thisApi(), overloads, typeAnalyzer, cw,
                        this, new OverloadSet.TraitOrObjectFactory(Opcodes.INVOKEVIRTUAL, cnb, this));
        cw.endBridges();
        debug("End of dump overloaded method chaining for ", x);
       
        debug("Process declarations for ", x);
        EachDeclaration each = new EachDeclaration();
        for (Decl d : header.getDecls()) {
            // This does not work yet.
            each.accepts(d, g -> d.accept(g));
        }
        debug("End of processing declarations for ", x);
        
        if (payload == null) each.accepts(x, g -> {
            CodeGen beforeFields = new CodeGen(initCodeGen);
            try {
                initCodeGen.instanceInitForObject(abstractSuperclass);
            } catch (RuntimeException | Error e) {
                beforeFields.fieldsAlone();
                throw e;
            }
        });
        each.end();
        
	debug("Dump method chaining for ", x);
        dumpMethodChaining(superInterfaces, false);
        // dumpErasedMethodChaining(superInterfaces, false);
        narrowingBridges(STypesUtil.declToTraitType(currentTraitObjectDecl));
	debug("End of dump method chaining for ", x);
        
        /* RTTI stuff */
        mv = cw.visitCGMethod(Opcodes.ACC_PUBLIC, // acccess
                                          Naming.RTTI_GETTER, // name
                                          Naming.STATIC_PARAMETER_GETTER_SIG, // sig
                                          null, // generics sig?
                                          null); // exceptions
        mv.visitCode();
        mv.visitFieldInsn(GETSTATIC, cnb.className, Naming.RTTI_FIELD, Naming.RTTI_CONTAINER_DESC);

        areturnEpilogue();
        
        emitRttiField(cnb);
        /* end RTTI stuff */
        
        lexEnv = savedLexEnv;

        optionalStaticsAndClassInitForTO(classId, cnb, isSingletonObject);
        
        if (cnb.isGeneric) {
            // the object's size conditions, which the class loader decides where it makes an instance
            NamingCzar.addSizeConditions(xldata, header.getWhereClause());
            cw.dumpClass( cnb.fileName, xldata.setTraitObjectTag(Naming.OBJECT_GENERIC_TAG) );
        } else {
            cw.dumpClass( cnb.className );
        }
        cw = prev;
        initializedInstanceFields_O = null;
        initializedStaticFields_TO = null;
        currentTraitObjectDecl = null;
        
        traitOrObjectName = null;

        inAnObject = savedInAnObject;
        
        // Needed (above) to embed a reference to the Rtti information for this type.
        RttiClassAndInterface(x,cnb, xldata);
        payloadObjectSuper = savedPayloadObject;
        debug("End forObjectDeclPrePass for ", x);
    }

    /**
     * @param cnb
     */
    public void emitRttiField(final ClassNameBundle cnb) {
        initializedStaticFields_TO.add(new InitializedStaticField() {

            @Override
            public void forClinit(MethodVisitor mv) {
                /*
                 * Need to initialize RTTI.
                 * If there are no static parameters, it is just
                 * the fortress RTTI type, .only.
                 * 
                 * If there ARE static parameters, need to generate a
                 * factory call.
                 * 
                 * NEW PLAN: do it in the rewriting phase during classloading.
                 * If this object is generic (has static args) it will be
                 * rewritten.  The reference, rewritten, will be to
                 * Someclassname LOX static args ROX $ RTTIc
                 * Therefore, look for:
                 * FieldInsn
                 * GETSTATIC
                 * rttiClassname ends in ROX $ RTTIc
                 * Extract stem
                 * Extract parameters
                 * Emit factory calls.
                 * 
                 */
                    String rttiClassName = Naming.stemClassToRTTIclass(cnb.className);
                    mv.visitFieldInsn(GETSTATIC, rttiClassName, Naming.RTTI_SINGLETON, Naming.RTTI_CONTAINER_DESC);
                    mv.visitFieldInsn(PUTSTATIC, cnb.className, Naming.RTTI_FIELD, Naming.RTTI_CONTAINER_DESC);
            }

            @Override
            public String asmName() {
                return Naming.RTTI_FIELD;
            }

            @Override
            public String asmSignature() {
                return Naming.RTTI_CONTAINER_DESC;
            }
            
        });
    }

    /**
     * @param classId
     * @param cnb
     * @param isSingletonObject
     */
   private void optionalStaticsAndClassInitForTO(Id classId, ClassNameBundle cnb, boolean isSingletonObject) {
        if (initializedStaticFields_TO.size() ==  0 && !isSingletonObject)
            return;

        MethodVisitor imv = cw.visitMethod(ACC_STATIC,
                                           "<clinit>",
                                           Naming.voidToVoid,
                                           null,
                                           null);
        for (InitializedStaticField isf : initializedStaticFields_TO) {
            isf.forClinit(imv);
            cw.visitField(
                    ACC_PUBLIC + ACC_STATIC + ACC_FINAL,
                    isf.asmName(), isf.asmSignature(),
                    null /* for non-generic */, null /* instance has no value */);
            // DRC-WIP
        }
        
        imv.visitInsn(RETURN);
        imv.visitMaxs(Naming.ignoredMaxsParameter, Naming.ignoredMaxsParameter);
        imv.visitEnd();
    }
   
   /**
    * Creates a basic initialization method that just calls the superclass constructor
    * with no parameters
    * 
    * @param extendedJavaClass - superclass constructor to be called
    */
   private void basicInitMethod(String extendedJavaClass) {
	   CodeGen initMethodCg = initializeInitMethod(Collections.<Param>emptyList());
       initMethodCg.instanceInitForObject( extendedJavaClass );
   }

   /**
    * sets up a CodeGen in which to create a initialization method for an object
    * 
    * @param params - input parameters to init function.  If empty, don't need to
    * 					add a self parameter either (might not be able to if not for an object/trait)
    * 					Note that this is needed to put stack parameters into the method scope
    * 					for the inputs.
    * @return
    */
   private CodeGen initializeInitMethod(List<Param> params) {
	   CodeGen initCodeGen = new CodeGen(this);
	   String init_sig = NamingCzar.jvmSignatureFor(params, "V", thisApi());

	   initCodeGen.mv = initCodeGen.cw.visitCGMethod(ACC_PUBLIC,
	                            "<init>",
	                            init_sig,
	                            null,
	                            null);
	   if (params.size() > 0 ) initCodeGen.addSelf();
	   return initCodeGen;
   }
   
   /**
    * Writes the code for the init method for a fortress object.  Pulls
    * from instanceFields to find VarCodeGen for fields and associated
    * initialization expressions which it might run in parallel 
    * 
    * @param classId
    * @param cnb
    * @param isSingletonObject
    */
  private void instanceInitForObject(String superClass) {
  
      mv.visitCode();
      mv.visitVarInsn(ALOAD, 0);
      mv.visitMethodInsn(INVOKESPECIAL, superClass, "<init>", Naming.voidToVoid);
       
      	if (instanceFields != null && instanceFields.size() > 0) {
      		
      		List<VarCodeGen> vcgs = instanceFields.getFields();
      		List<Type> types = instanceFields.getFieldTypes();
      		List<Expr> initializers = instanceFields.getFieldInitializers();
      		Type type = types.size() == 1 ? types.get(0) : NodeFactory.makeTupleType(types);
      		
      		
      		if (pa.worthParallelizing(
      				ExprFactory.makeTupleExpr(
      						NodeFactory.internalSpan,
      						initializers))) {
                forExprsParallel(initializers, type, vcgs);
            } else {
                forExprsSerial(initializers, type, vcgs);
            }
      		
      	}
      
      	voidEpilogue();
   }

   private void emitErasedClassFor(ClassNameBundle cnb, TraitObjectDecl x) {
        String classFile = cnb.stemClassName;
        String classFileOuter = cnb.stemClassName;

        traitOrObjectName = classFile;
        //String classDesc = NamingCzar.internalToDesc(classFile);

        // need to adapt this code

        // need to include erased superinterfaces
        // need to

        String[] superInterfaces = new String[0];

        CodeGenClassWriter prev = cw;
        cw = new CodeGenClassWriter(ClassWriter.COMPUTE_FRAMES, cw);
        cw.visitSource(NodeUtil.getSpan(x).begin.getFileName(), null);
        cw.visit( InstantiatingClassloader.JVM_BYTECODE_VERSION,
                  ACC_PUBLIC | ACC_ABSTRACT | ACC_INTERFACE,
                  classFile, null, NamingCzar.internalObject, superInterfaces);

        cw.dumpClass( classFileOuter );

        cw = prev;
    }

    // This returns a list rather than a set because the order matters;
    // we should guarantee that we choose a consistent order every time.
    private List<VarCodeGen> getFreeVars(Node n) {
       return getFreeVars(n, null);
    }
    private List<VarCodeGen> getFreeVars(Node n, BASet<VarType> free_type_vars) {
        BASet<IdOrOp> allFvs = fv.freeVars(n);
        List<VarCodeGen> vcgs = new ArrayList<VarCodeGen>();
        if (allFvs == null)
            throw sayWhat((ASTNode)n," null free variable information!");
        else {
            for (IdOrOp v : allFvs) {
                VarCodeGen vcg = getLocalVarOrNull(v);
                if (vcg != null) {
                    vcgs.add(vcg);
                    Type t = vcg.fortressType;
                    if (free_type_vars != null && t instanceof VarType) {
                        free_type_vars.add((VarType) t);
                    }
                }
            }
            return vcgs;
        }
    }

    // This returns a list of free vars plus the current BaseTask.
    private List<VarCodeGen> getTaskFreeVars(Node n) {
        List<VarCodeGen> vcgs = new ArrayList<VarCodeGen>();
        vcgs.add(new VarCodeGen.BaseTaskVar(this));
        vcgs.addAll(getFreeVars(n));
        return vcgs;
    }

    private BATree<String, VarCodeGen>
            createTaskLexEnvVariables(String taskClass, List<VarCodeGen> freeVars) {

        BATree<String, VarCodeGen> result =
            new BATree<String, VarCodeGen>(StringHashComparer.V);

        for (VarCodeGen v : freeVars) {
            String name = v.getName();
            
            if (v.isAMutableLocalVar())
                result.put(name, new VarCodeGen.MutableTaskVarCodeGen((VarCodeGen.LocalMutableVar) v,
                                                                      taskClass,
                                                                      thisApi(), cw, mv));
            else if (v.isAMutableTaskVar())
                result.put(name, new VarCodeGen.MutableTaskVarCodeGen((VarCodeGen.MutableTaskVarCodeGen) v,
                                                                      taskClass,
                                                                      thisApi(), cw, mv));
            else if (v.isAMutableStaticBinding())
                result.put(name, new VarCodeGen.MutableTaskVarCodeGen((VarCodeGen.MutableStaticBinding) v,
                                                                      taskClass,
                                                                      thisApi(), cw, mv));
            else result.put(name, new VarCodeGen.TaskVarCodeGen(v, taskClass, thisApi(), cw));
        }
        return result;
    }

    private void generateTaskInit(String baseClass,
                                  String initDesc,
                                  List<VarCodeGen> freeVars) {

        mv = cw.visitCGMethod(ACC_PUBLIC, "<init>", initDesc, null, null);
        mv.visitCode();

        // Call task superclass constructor
        mv.visitVarInsn(ALOAD, mv.getThis());

        mv.visitMethodInsn(INVOKESTATIC, baseClass, "getCurrentTask", "()" + NamingCzar.descFortressBaseTask);
        mv.visitMethodInsn(INVOKESPECIAL, baseClass,
                           "<init>", "(" + NamingCzar.descFortressBaseTask + ")V");

        // mv.visitVarInsn(ALOAD, mv.getThis());

        // Stash away free variables Warning: freeVars contains
        // VarCodeGen objects from the parent context, we must look
        // these up again in the child context or we'll get incorrect
        // code (or more usually the compiler will complain).
        int varIndex = 1;
        for (VarCodeGen v0 : freeVars) {
            VarCodeGen v = lexEnv.get(v0.getName());
            mv.visitVarInsn(ALOAD, varIndex++);
            v.assignHandle(mv);
        }

        voidEpilogue();
    }

    private void generateFnExprInit(String baseClass,
                                  String initDesc,
                                  List<VarCodeGen> freeVars) {

        mv = cw.visitCGMethod(ACC_PUBLIC, "<init>", initDesc, null, null);
        mv.visitCode();

        // Call task superclass constructor
        mv.visitVarInsn(ALOAD, mv.getThis());

        mv.visitMethodInsn(INVOKESPECIAL, baseClass, "<init>", "()V");
        // mv.visitVarInsn(ALOAD, mv.getThis());

        // Stash away free variables Warning: freeVars contains
        // VarCodeGen objects from the parent context, we must look
        // these up again in the child context or we'll get incorrect
        // code (or more usually the compiler will complain).
        int varIndex = 1;
        for (VarCodeGen v0 : freeVars) {
            VarCodeGen v = lexEnv.get(v0.getName());
            mv.visitVarInsn(ALOAD, varIndex++);
            v.assignHandle(mv);
        }

        voidEpilogue();
    }



    private void generateTaskCompute(String className, Expr x, String result) {
        mv = cw.visitCGMethod(ACC_PUBLIC + ACC_FINAL,
                                  "compute", "()V", null, null);
        mv.visitCode();

        // Debugging CHF
        //        mv.visitLdcInsn("Look Here: " + className + ":" + x);
        //
        //        mv.visitMethodInsn(INVOKESTATIC, NamingCzar.internalFortressString, NamingCzar.make,
        //                     NamingCzar.makeMethodDesc(NamingCzar.descString, NamingCzar.descFortressString));
        //        mv.visitMethodInsn(INVOKESTATIC, "native/com/sun/fortress/nativeHelpers/simplePrintln", "nativePrintln",
        //                   NamingCzar.makeMethodDesc(NamingCzar.descFortressString, NamingCzar.descFortressVoid));
        //

        // The task itself is in slot 0: a local of the arm takes a later one.
        mv.reserveSlot0();

        mv.visitVarInsn(ALOAD, mv.getThis());
        mv.visitMethodInsn(INVOKESTATIC, 
                           NamingCzar.fortressBaseTask,
                           "setTask", 
                           "(" + NamingCzar.descFortressBaseTask + ")V");

        // Nothing stays on the operand stack across the arm's body: a try or
        // an atomic block in it branches from a handler, which clears the stack.
        x.accept(this);
        mv.visitVarInsn(ALOAD, mv.getThis());
        mv.visitInsn(SWAP);
        mv.visitFieldInsn(PUTFIELD, className, "result", result);
        voidEpilogue();
    }

    /* The name of a task class's arm in the task trace, where the arm runs in line
       (runArmInLine): a static field that the class's initializer fills with the name of the
       class as it is loaded, for the instance of a generic arm the instance's name. */
    private static final String TASK_TRACE_NAME = "traceName$";

    private void generateTaskTraceName(String className) {
        cw.visitField(ACC_PUBLIC + ACC_STATIC + ACC_FINAL, TASK_TRACE_NAME, NamingCzar.descString, null, null);
        mv = cw.visitCGMethod(ACC_STATIC, "<clinit>", Naming.voidToVoid, null, null);
        mv.visitCode();
        mv.visitMethodInsn(INVOKESTATIC, NamingCzar.fortressBaseTask, "callerClassName", "()" + NamingCzar.descString);
        mv.visitFieldInsn(PUTSTATIC, className, TASK_TRACE_NAME, NamingCzar.descString);
        voidEpilogue();
    }

    // I'm just a stub.  Someday I'll have a body that updates the changed local variables.
    private BATree<String, VarCodeGen> restoreFromTaskLexEnv(BATree<String,VarCodeGen> old, BATree<String,VarCodeGen> task) {
        return task;
    }


    public String taskConstructorDesc(List<VarCodeGen> freeVars) {
        // And their types
        String result = "(";

        for (VarCodeGen v : freeVars) {
            if (v.isAMutableLocalVar()  || v.isAMutableTaskVar() || v.isAMutableStaticBinding())
                result = result + NamingCzar.descFortressMutableFValueInternal;
            else result = result + NamingCzar.jvmTypeDesc(v.fortressType, thisApi(), Flatten.Role.ELEMENT);
        }
        return result + ")V";
    }

    // This sets up the parallel task construct.
    // Caveat: We create separate taskClasses for every task
    public String delegate(Expr x, String result, String init, List<VarCodeGen> freeVars, BASet<VarType> fvts) {

        PCNforClosure names = templateOverFreeTypes(NamingCzar.gensymTaskName(packageAndClassName, taskClasses), fvts);
        String className = names.PCN;

        debug("delegate creating class ", className, " node = ", x,
              " constructor type = ", init, " result type = ", result);

        // Create a new environment, and codegen task class in it.
        CodeGen cg = new CodeGen(this);
        cg.cw = new CodeGenClassWriter(ClassWriter.COMPUTE_FRAMES, cw);
        cg.cw.visitSource(NodeUtil.getSpan(x).begin.getFileName(), null);

        cg.lexEnv = cg.createTaskLexEnvVariables(className, freeVars);
        // WARNING: result may need mangling / NamingCzar-ing.
        cg.cw.visitField(ACC_PUBLIC, "result", result, null, null);

        cg.cw.visit(InstantiatingClassloader.JVM_BYTECODE_VERSION, ACC_PUBLIC + ACC_SUPER + ACC_FINAL,
                    className, null, NamingCzar.fortressBaseTask, null);

        cg.generateTaskInit(NamingCzar.fortressBaseTask, init, freeVars);

        cg.generateTaskCompute(className, x, result);
        cg.generateTaskTraceName(className);

        cg.cw.dumpClass(names.PCNOuter, names.xldata);

        this.lexEnv = restoreFromTaskLexEnv(cg.lexEnv, this.lexEnv);
        return className;
    }

//    public void constructTaskWithFreeVars(String cname, List<VarCodeGen> freeVars, String sig) {
//            mv.visitTypeInsn(NEW, cname);
//            mv.visitInsn(DUP);
//
//            for (VarCodeGen v : freeVars) {
//                if (!(v.isAMutableLocalVar()  || v.isAMutableTaskVar()))
//                    conditionallyCastParameter((Expr)null, v.fortressType);
//                v.pushHandle(mv);
//            }
//            mv.visitMethodInsn(INVOKESPECIAL, cname, "<init>", sig);
//    }

    public void constructWithFreeVars(String cname, List<VarCodeGen> freeVars, String sig) {
            mv.visitTypeInsn(NEW, cname);
            mv.visitInsn(DUP);
            // Push the free variables in order.
            for (VarCodeGen v : freeVars) {
                v.pushHandle(mv);
                if (!(v.isAMutableLocalVar()  || v.isAMutableTaskVar() || v.isAMutableStaticBinding()))
                    conditionallyCastParameter((Expr)null, v.fortressType);
            }
            mv.visitMethodInsn(INVOKESPECIAL, cname, "<init>", sig);
    }

    // Evaluate args in parallel.  (Why is profitability given at a
    // level where we can't ask the qustion here?)
    // Leave the results (in the order given) on the stack when vcgs==null;
    // otherwise use the provided vcgs to bind corresponding values.
    public void forExprsParallel(List<? extends Expr> args, Type domain_type, List<VarCodeGen> vcgs) {
        boolean clearStackAtEnd = false;
        genParallelExprs(args, domain_type, vcgs, clearStackAtEnd);
    }

    // Evaluate args serially, from left to right.
    // Leave the results (in the order given) on the stack when vcgs==null;
    // otherwise use the provided vcgs to bind corresponding values.
    public void forExprsSerial(List<? extends Expr> args, Type domain_type, List<VarCodeGen> vcgs) {
        
        List<Type> domain_types;
        if (args.size() != 1 && domain_type instanceof TupleType) {
            TupleType tdt = (TupleType) domain_type;
            domain_types = tdt.getElements();
        } else {
            domain_types = Collections.singletonList(domain_type);
        }
        if (vcgs == null) {
            int i = 0;
            for (Expr arg : args) {
                receiveAt(arg, domain_types.get(i));
                arg.accept(this);
                conditionallyCastParameter(arg, domain_types.get(i++));
            }
        } else {
            int n = args.size();
            if (args.size() != vcgs.size()) {
                throw sayWhat(args.get(0), "Internal error: number of args does not match number of consumers.");
            }
            for (int i = 0; i < n; i++) {
                VarCodeGen vcg = vcgs.get(i);
                args.get(i).accept(this);
                conditionallyCastParameter(Wrapper.make(vcg.fortressType), domain_types.get(i));
                castToTypeBelow(args.get(i), domain_types.get(i));
                vcg.assignValue(mv);
            }
        }
    }

    public void forOpExpr(OpExpr x) {
        debug("forOpExpr ", x, " op = ", x.getOp(),
                     " of class ", x.getOp().getClass(),  " args = ", x.getArgs());
        // A negative constant at a program's type: its minus on the coercion's
        // result is one value for the place, made once with the coercion (P-176).
        _RewriteFnApp negated = negatedNumeralSite(x);
        if (negated != null && negated != emittingNumeralSite) {
            numeralSite(x, negated, NamingCzar.jvmTypeDesc(x.getInfo().getExprType().unwrap(), thisApi(), Flatten.Role.FIELD));
            return;
        }
        negated = negatedGenericNumeral(x);
        if (negated != null && negated != emittingNumeralSite &&
            genericNumeralPlace(x, negated, x.getInfo().getExprType().unwrap()))
            return;
        FunctionalRef op = x.getOp();
        List<Expr> args = x.getArgs();

        Type domain_type = ((ArrowType)(op.getInfo().getExprType().unwrap())).getDomain();
        
        /* One operand at an operator whose domain is (), as in BIG OPLUS[\T\](), or a tuple type:
         * the operator takes no JVM parameter, or one for each of the tuple's elements, as a
         * function does. */
        boolean asArgument = args.size() == 1 && domain_type instanceof TupleType;
        int savedParamCount = paramCount;
        if (asArgument)
            evalArg(x, domain_type, args.get(0));
        else
            evaluateSubExprsAppropriately(x, domain_type, args);

        callArgsForAssumption = args;
        try {
            op.accept(this);
        } finally {
            callArgsForAssumption = null;
            if (asArgument) paramCount = savedParamCount;
        }
    }

    /**
     * @param x
     * @param args
     */
    private void evaluateSubExprsAppropriately(ASTNode x, Type domain_type, List<Expr> args) {
        if (domain_type instanceof TupleType && ((TupleType) domain_type).getVarargs().isSome()) {
            evalVarargsArgs(x, (TupleType) domain_type, null, args);
            return;
        }
        if (pa.worthParallelizing(x)) {
            forExprsParallel(args, domain_type, null);
        } else {
            List<Type> domain_types;
            if (args.size() != 1 && domain_type instanceof TupleType) {
                TupleType tdt = (TupleType) domain_type;
                domain_types = tdt.getElements();
            } else {
                domain_types = Collections.singletonList(domain_type);
            }
            int i = 0;
            for (Expr arg : args) {
                arg.accept(this);
                conditionallyCastParameter(arg, domain_types.get(i));
                i++;
            }
        }
    }

    public void forOpRef(OpRef x) {
        forFunctionalRef(x);
   }

    public void forCharLiteralExpr(CharLiteralExpr x) {
        // This is cheating, but the best we can do for now.
        // We make a FJavaString and push it on the stack.
        debug("forCharLiteral ", x);
        addLineNumberInfo(x);
        mv.visitLdcInsn(x.getCharVal());
        addLineNumberInfo(x);
        mv.visitMethodInsn(INVOKESTATIC, NamingCzar.internalFortressCharacter, NamingCzar.make,
                           Naming.makeMethodDesc(NamingCzar.descCharacter, NamingCzar.descFortressCharacter));
    }
    
    public void forStringLiteralExpr(StringLiteralExpr x) {
        // This is cheating, but the best we can do for now.
        // We make a FJavaString and push it on the stack.
        debug("forStringLiteral ", x);
        addLineNumberInfo(x);
        mv.visitLdcInsn(x.getText());
        addLineNumberInfo(x);
        mv.visitMethodInsn(INVOKESTATIC, NamingCzar.internalFortressJavaString, NamingCzar.make,
                           Naming.makeMethodDesc(NamingCzar.descString, NamingCzar.descFortressJavaString));
    }

    public void forSubscriptExpr(SubscriptExpr x) {
        // TODO: FIX!!  Only works for string subscripting.  Why does this
        // AST node still exist at all at this point in compilation??
        // It ought to be turned into a MethodInvocation.
        // JWM 9/4/09

        // This is more true than ever now that we have ZZ32Vector and StringVector,
        // but I couldn't figure out where/how to add it to the proper desugaring phase.
	if (x == x) throw new Error("Should not be a subscriptExpr here in codegen!");

        debug("forSubscriptExpr ", x);
        Expr obj = x.getObj();
        List<Expr> subs = x.getSubs();
        Option<Op> maybe_op = x.getOp();
        List<StaticArg> staticArgs = x.getStaticArgs();
        boolean canCompile = staticArgs.isEmpty() && maybe_op.isSome() && (obj instanceof VarRef);
        if (!canCompile) throw sayWhat(x);
        Op op = maybe_op.unwrap();
        VarRef var = (VarRef) obj;
        Id id = var.getVarId();

        debug("ForSubscriptExpr  ", x, "obj = ", obj,
              " subs = ", subs, " op = ", op, " static args = ", staticArgs,
              " varRef = ", NamingCzar.idOrOpToString(id));

        
         var.accept(this);

         for (Expr e : subs) {
             debug("calling accept on ", e);
             e.accept(this);
         }
         addLineNumberInfo(x);

         VarCodeGen vcg = getLocalVarOrNull(id);
         if (vcg == null)
             throw new RuntimeException("Bad VCG");

         String ZZ32Sig = "Lcom/sun/fortress/compiler/runtimeValues/FZZ32;";
         String args = "(";

         for (int i = 0; i < subs.size(); i++)
             args = args + ZZ32Sig;

         args = args + ")";

         if (vcg.fortressType.toString().equals("StringVector"))
             mv.visitMethodInsn(INVOKEVIRTUAL,
                                NamingCzar.jvmTypeDesc(vcg.fortressType, thisApi(), Flatten.Role.CLASS),
                                NamingCzar.idOrOpToString(op),
                                args + "Lcom/sun/fortress/compiler/runtimeValues/FJavaString;");
         else if (vcg.fortressType.toString().equals("ZZ32Vector"))
             mv.visitMethodInsn(INVOKEVIRTUAL,
                            NamingCzar.jvmTypeDesc(vcg.fortressType, thisApi(), Flatten.Role.CLASS),
                            NamingCzar.idOrOpToString(op),
                                args + "Lcom/sun/fortress/compiler/runtimeValues/FZZ32;");

         else throw new CompilerError("Unknow Vector type: " + vcg.fortressType);
    }

    public void forTraitDecl(TraitDecl x) {
        debug("forTraitDecl", x);
        TraitTypeHeader header = x.getHeader();
        Id traitname = (Id) header.getName();
        String traitname_string = traitname.getText();
        if (traitname_string.equals("Any") &&
                traitname.getApiName().isNone()) {
            String api_stringname = thisApi().getText();
            if (api_stringname.equals("AnyType")) 
                return;
        }
        TraitTypeHeader original_header = x.getHeader();
        List<TraitTypeWhere> extendsC = header.getExtendsClause();
        boolean canCompile =
            // NOTE: Presence of excludes or comprises clauses should not
            // affect code generation once type checking is complete.
            header.getThrowsClause().isNone() &&  // no throws clause
            header.getContract().isNone() &&      // no contract
            Modifiers.TraitMod.containsAll(header.getMods());
        debug("forTraitDecl", x,
                    " decls = ", header.getDecls(), " extends = ", extendsC);
        if ( !canCompile ) throw sayWhat(x);

        // Map<String, String> xlation = new HashMap<String, String>();
        List<String> splist = new ArrayList<String>();
        List<StaticParam> original_static_params = header.getStaticParams();
        
        Naming.XlationData xldata = 
            xlationData(Naming.TRAIT_GENERIC_TAG);

//       First let's do the interface class
//        String classFile = NamingCzar.makeInnerClassName(packageAndClassName,
//                                                         NodeUtil.getName(x).getText());

        /*
         * This will want refactoring into NamingCzar sooner or later.
         * I decided that the least-confusion convention for implementing
         * classes for generic traits was to use the Generic[\parameters\]$whatever
         * convention.  This may require enhancements to the mangling code, but
         * once that is done it will cause least-confusion for everyone else
         * later.
         */
        Id classId = NodeUtil.getName(x);
        
        ClassNameBundle cnb = new_ClassNameBundle(classId, original_static_params, xldata);
        NamingCzar.addSizeConditions(xldata, header.getWhereClause());
        
        String erasedSuperI = EMIT_ERASED_GENERICS && cnb.isGeneric ?
                cnb.stemClassName
                : "";
                
        if (EMIT_ERASED_GENERICS && cnb.isGeneric) {
           emitErasedClassFor(cnb, (TraitObjectDecl) x);
        }

        inATrait = true;
        currentTraitObjectDecl = x;

        springBoardClass = cnb.className + NamingCzar.springBoard;
        String springBoardClassOuter = cnb.fileName + NamingCzar.springBoard;

        String abstractSuperclass;
        traitOrObjectName = cnb.className;
        String[] superInterfaces = NamingCzar.extendsClauseToInterfaces(
                extendsC, component.getName(), erasedSuperI);
        if (cnb.className.equals("fortress/AnyType$Any")) {
            superInterfaces = new String[0];
            abstractSuperclass = NamingCzar.FValueType;
        } else {
            abstractSuperclass = superInterfaces[0] + NamingCzar.springBoard;
        }
        CodeGenClassWriter prev = cw;
        cw = new CodeGenClassWriter(ClassWriter.COMPUTE_FRAMES, prev);
        cw.visitSource(NodeUtil.getSpan(x).begin.getFileName(), null);
        cw.visit( InstantiatingClassloader.JVM_BYTECODE_VERSION,
                  ACC_PUBLIC | ACC_ABSTRACT | ACC_INTERFACE,
                  cnb.className, null, NamingCzar.internalObject, superInterfaces);
        
        dumpTraitMethodSigs(header.getDecls());
        /* The methods at a tuple's elements where the trait's extends clause fixes a
         * supertrait's type parameter at a tuple: a call through the interface names them. */
        new CodeGen(this, STypesUtil.analyzerInside(header, typeAnalyzer))
            .tupleElementsMethods(STypesUtil.declToTraitType(x), null);

        initializedStaticFields_TO = new ArrayList<InitializedStaticField>();
        //no instance fields for traits
        
        emitRttiField(cnb);
        
        optionalStaticsAndClassInitForTO(classId, cnb, false);

        if (cnb.isGeneric ) {
            cw.dumpClass( cnb.fileName, xldata );
        } else {
            cw.dumpClass( cnb.fileName );
        }

        // Doing this to get an extended type analyzer for overloaded method chaining.
        CodeGen newcg = new CodeGen(this, STypesUtil.analyzerInside(header, typeAnalyzer));

        // Now let's do the springboard inner class that implements this interface.
        newcg.cw = new CodeGenClassWriter(ClassWriter.COMPUTE_FRAMES, prev);
        newcg.cw.visitSource(NodeUtil.getSpan(x).begin.getFileName(), null);
        // Springboard *must* be abstract if any methods / fields are abstract!
        // In general Springboard must not be directly instantiable.
        newcg.cw.visit(InstantiatingClassloader.JVM_BYTECODE_VERSION, ACC_PUBLIC | ACC_ABSTRACT, springBoardClass,
                 null, abstractSuperclass, new String[] { cnb.className } );
        
        debug("Start writing springboard class ",
              springBoardClass);

        // simple init method
        newcg.basicInitMethod(abstractSuperclass);
        
        debug("Finished init method ", springBoardClass);

        newcg.initializedStaticFields_TO = new ArrayList<InitializedStaticField>();

        // Overloads will tell us which methods need forwarding,
        // but they don't yet.
        /* The bridges from inherited declarations and the dispatch methods among them, each
         * where the trait's own methods leave its name and descriptor free (CodeGenClassWriter). */
        newcg.cw.startBridges();
        Map<IdOrOpOrAnonymousName, MultiMap<Integer, Functional>> overloads =
            newcg.dumpOverloadedMethodChaining(superInterfaces, true);
        
        if (OVERLOADED_METHODS)
            newcg.typeLevelOverloadedNamesAndSigs =
                generateTopLevelOverloads(thisApi(), overloads, newcg.typeAnalyzer, newcg.cw, newcg,
                        new OverloadSet.TraitOrObjectFactory(Opcodes.INVOKEINTERFACE, cnb, newcg));
        newcg.cw.endBridges();
                
        newcg.dumpTraitDecls(header.getDecls());
        newcg.dumpMethodChaining(superInterfaces, true);
        // dumpErasedMethodChaining(superInterfaces, true);
                
        newcg.optionalStaticsAndClassInitForTO(classId, cnb, false);
 
        debug("Finished dumpDecls ", springBoardClass);
        if (cnb.isGeneric ) {
            /* Not dead sure this is right
             * Reasoning is that if the springboard IS ever referenced in a
             * generic context (how????) it is in fact a class, so it needs
             * INVOKEVIRTUAL.
             */
            newcg.cw.dumpClass( springBoardClassOuter, xldata.setTraitObjectTag(Naming.OBJECT_GENERIC_TAG) );
        } else {
            newcg.cw.dumpClass( springBoardClassOuter );
        }
        
        // Now lets dump out the functional methods at top level.
        cw = prev;

        emittingFunctionalMethodWrappers = true;
        // Have to use the origial header to get the signatures right.
        dumpTraitDecls(original_header.getDecls());
        
        emitOrphanedFunctionalMethods(traitname);
       
        emittingFunctionalMethodWrappers = false;

        debug("Finished dumpDecls for parent");
        inATrait = false;
        currentTraitObjectDecl = null;
        traitOrObjectName = null;
        springBoardClass = null;
        initializedStaticFields_TO = null;
        
        RttiClassAndInterface(x,cnb, xldata);
    }
    
    private void RttiClassAndInterface(TraitObjectDecl tod,
                                       ClassNameBundle cnb,
                                       Naming.XlationData xldata) {
        
        TraitTypeHeader header = tod.getHeader();

        IdOrOpOrAnonymousName name = header.getName();
        List<StaticParam> sparams = header.getStaticParams();
        
        HashMap<Id, TraitIndex> transitive_extends =
            STypesUtil.allSupertraits(tod, typeAnalyzer);

        HashMap<String, Tuple2<TraitIndex, List<StaticArg>>> transitive_extends_opr_tagged =
            oprTagSupertraitsAndArgs(STypesUtil.allSupertraitsAndStaticArgs(tod, typeAnalyzer));
        
        HashMap<String, Tuple2<TraitIndex, List<StaticArg>>> direct_extends_opr_tagged =
            oprTagSupertraitsAndArgs(STypesUtil.immediateSupertraitsAndStaticArgs(tod, typeAnalyzer));
        
        
        HashMap<Id, TraitIndex> direct_extends =
            STypesUtil.immediateSupertraits(tod, typeAnalyzer);
        
        HashMap<Id, List<StaticArg>> direct_extends_args =
            STypesUtil.immediateSupertraitsStaticArgs(tod, typeAnalyzer);
        
        int d_e_size = direct_extends.size();

        CodeGenClassWriter prev = cw;
        cw = new CodeGenClassWriter(ClassWriter.COMPUTE_FRAMES, prev);

        /*
         * x$RTTIi
         * extends y$RTTIi for each y in extend_s

         * for each static parameter of x, declares method "asX"#number

         * x$RTTIc
         * implements x$RTTIi

         * fields
         * for each y in extend_s, one field, initially null, type y$RttiClass
         * for each z in static parameters, one field, init in constructor

         * constructor (init method)
         * parameters for static parameters, if any.
         * 
         * if no static parameters, then a static field initialized to the
         * single value of the type.
         * if static parameters, then a static field initialized to a map of
         * some sort, plus a factory receiving static parameters, that checks
         * the map, and allocates the type as necessary.

         * lazy_init method
         * for each y in extend_s, field = new y$RTTIc(type parameters).
         * type parameters need thinking about how we put them together.
         * If extends A[B[T]], should be new A$RTTIc(new B$RTTIc(T))
         * Seems like a factory would be appropriate, to avoid senseless
         * duplication of type parameters.

         * methods
         * for each static parameter #N of each type T in transitive_extends,
         * there needs to be a method as"T"#N.  For all non-self types, the
         * method will check lazy_init, and then delegate to the first type
         * in extend_s that has T in its own transitive_extends.  For T=self,
         * return the value of the appropriate static parameter.

         */
        
        /*
         * x$RTTIi
         * extends y$RTTIi for each y in extend_s
         */
        
        Naming.XlationData original_xldata = xldata;
        List<String> opr_params = oprsFromKindParamList(xldata.staticParameterKindNamePairs());
        xldata = opr_params.size() == 0 ? null : xlationData(Naming.RTTI_GENERIC_TAG);
        for (String opr_param : opr_params)
            xldata.addKindAndNameToStaticParams(Naming.XL_OPR, opr_param);
        String stemClassName =
            Naming.oprArgAnnotatedRTTI(cnb.stemClassName,
                    opr_params);
        
        
        String rttiInterfaceName = Naming.stemInterfaceToRTTIinterface(stemClassName);
        String rttiInterfaceFileName =
            opr_params.size() == 0 ? rttiInterfaceName : 
            Naming.stemInterfaceToRTTIinterface(Naming.fileForOprTaggedGeneric(cnb.stemClassName));
        
        String[] superInterfaces = new String[d_e_size];
        
        Id[] direct_extends_keys = new Id[d_e_size]; // will use in lazyInit
        {
        int i = 0;
        for (Id extendee : direct_extends.keySet()) {
            List<StaticArg> ti_args = direct_extends_args.get(extendee);
            String extendeeIlk = oprTaggedGenericStemNameSA(extendee, ti_args);

//            String extendeeIlk =
//                NamingCzar.jvmClassForToplevelTypeDecl(extendee,"",
//                        packageAndClassName);
            direct_extends_keys[i] = extendee;
            superInterfaces[i++] = Naming.stemInterfaceToRTTIinterface(extendeeIlk);
         }
        }
        
        cw.visitSource(NodeUtil.getSpan(tod).begin.getFileName(), null);
        cw.visit( InstantiatingClassloader.JVM_BYTECODE_VERSION,
                  ACC_PUBLIC | ACC_ABSTRACT | ACC_INTERFACE,
                  rttiInterfaceName, null,
                  NamingCzar.internalObject, superInterfaces);
        
        /*
         * for each static parameter of x, declares method "asX"#number
         */
        {
            int i = Naming.STATIC_PARAMETER_ORIGIN;
            for (StaticParam sp : sparams) {
                if (! (sp.getKind() instanceof KindOp) ) {
                String method_name =
                    Naming.staticParameterGetterName(stemClassName, i);
                mv = cw.visitCGMethod(
                        ACC_ABSTRACT + ACC_PUBLIC, method_name,
                        Naming.STATIC_PARAMETER_GETTER_SIG, null, null);
                mv.visitMaxs(Naming.ignoredMaxsParameter,
                        Naming.ignoredMaxsParameter);
                mv.visitEnd();
                i++;
                }
            }
        }

        cw.dumpClass( rttiInterfaceFileName, xldata);
        
        cw = new CodeGenClassWriter(ClassWriter.COMPUTE_FRAMES, prev);

        /*
         * x$RTTIc
         * implements x$RTTIi
         */

        superInterfaces = new String[1];
        superInterfaces[0] = rttiInterfaceName;
        String rttiClassName =  Naming.stemClassToRTTIclass(stemClassName);
        String rttiClassFileName =  opr_params.size() == 0 ? rttiClassName : 
            Naming.stemClassToRTTIclass(Naming.fileForOprTaggedGeneric(cnb.stemClassName));

        cw.visitSource(NodeUtil.getSpan(tod).begin.getFileName(), null);
        cw.visit( InstantiatingClassloader.JVM_BYTECODE_VERSION,
                  ACC_PUBLIC, rttiClassName, null,
                  Naming.RTTI_CONTAINER_TYPE, superInterfaces);
        
        /*
         * fields
         * for each y in extend_s, one field, initially null, type y$RttiClass
         * for each z in static parameters, one field, init in constructor
         */
        
        for (Id extendee : direct_extends.keySet()) {
            
            // This yutch is repeated below in lazyInit; needs cleanup.
            List<StaticArg> ti_args = direct_extends_args.get(extendee);
            String extendeeIlk = oprTaggedGenericStemNameSA(extendee, ti_args);

            // note fields are volatile because of double-checked locking below
            cw.visitField(ACC_PRIVATE + ACC_VOLATILE,
                    extendeeIlk, Naming.RTTI_CONTAINER_DESC, null, null);
         }
 
        // Fields and Getters for static parameters
        int count_non_opr_sparams;
        {
            int i = Naming.STATIC_PARAMETER_ORIGIN;
            for (StaticParam sp : sparams) {
                if (! (sp.getKind() instanceof KindOp) ) {
                    String spn = sp.getName().getText();
                    String stem_name = stemClassName;
                    InstantiatingClassloader.fieldAndGetterForStaticParameter(cw, stem_name, spn, i);           
                    i++;
                }
            }
            count_non_opr_sparams = i - Naming.STATIC_PARAMETER_ORIGIN;
        }

        /*
         * constructor (init method)
         * parameters for static parameters, if any.
         */
        final int sparams_size = count_non_opr_sparams;
        {
            // Variant of this code in InstantiatingClassloader
            String init_sig =
                InstantiatingClassloader.jvmSignatureForOnePlusNTypes("java/lang/Class", sparams_size, Naming.RTTI_CONTAINER_TYPE, "V");
            mv = cw.visitCGMethod(ACC_PUBLIC, "<init>", init_sig, null, null);
            mv.visitCode();
            
            mv.visitVarInsn(ALOAD, 0); // this
            mv.visitVarInsn(ALOAD, 1); // class
            mv.visitMethodInsn(INVOKESPECIAL, Naming.RTTI_CONTAINER_TYPE, "<init>", "(Ljava/lang/Class;)V");
            
            int pno = 2; // 1 is java class
            for (StaticParam sp : sparams) {
                if (! (sp.getKind() instanceof KindOp) ) {
                    String spn = sp.getName().getText();
                    // not yet this;  sp.getKind();
                    mv.visitVarInsn(ALOAD, 0);
                    mv.visitVarInsn(ALOAD, pno);
                    mv.visitFieldInsn(PUTFIELD, rttiClassName, spn,
                            Naming.RTTI_CONTAINER_DESC);
                    pno++;
                }
            }
            
            voidEpilogue();
        }
        
        cw.visitField(ACC_PRIVATE + ACC_VOLATILE,
                "initFlag", "Ljava/lang/Object;", null, null);
        
        /*
         * static singleton or static map + factory.
         */
        if (sparams_size == 0) {
            // static, initialized to single instance of self
            cw.visitField(ACC_PUBLIC + ACC_STATIC + ACC_FINAL,
                    Naming.RTTI_SINGLETON, Naming.RTTI_CONTAINER_DESC, null, null);
            
            mv = cw.visitCGMethod(ACC_STATIC, "<clinit>", "()V", null, null);
            mv.visitCode();
            // new
            mv.visitTypeInsn(NEW, rttiClassName);
            // init
            mv.visitInsn(DUP);
            mv.visitLdcInsn(org.objectweb.asm.Type.getType(cnb.classDesc));
            mv.visitMethodInsn(INVOKESPECIAL, rttiClassName, "<init>", "(Ljava/lang/Class;)V");
            // store
            mv.visitFieldInsn(PUTSTATIC, rttiClassName,
                    Naming.RTTI_SINGLETON, Naming.RTTI_CONTAINER_DESC);                

            voidEpilogue();

            if (payloadObjectSuper != null) {
                /* A payload object's RTTI names its type by its payload class, as descriptors
                   do, where a static argument's name is formed from it (RTHelpers); its class
                   stays the object's, which lies below the classes of its traits' RTTIs. */
                mv = cw.visitCGMethod(ACC_PUBLIC, "className", "()Ljava/lang/String;", null, null);
                mv.visitCode();
                mv.visitLdcInsn(Naming.dotToSep(Naming.demangleFortressIdentifier(Naming.sepToDot(payloadObjectSuper))));
                areturnEpilogue();
            }
        } else {
            InstantiatingClassloader.
            emitDictionaryAndFactoryForGenericRTTIclass(cw, rttiClassName,
                    sparams_size, original_xldata);           
        }
        
        /*
         * lazy_init method
         * for each y in extend_s, field = new y$RTTIc(type parameters).
         * type parameters need thinking about how we put them together.
         * If extends A[B[T]], should be new A$RTTIc(new B$RTTIc(T))
         * Seems like a factory would be appropriate, to avoid senseless
         * duplication of type parameters.
         */
        if (d_e_size > 0)
        {
            mv = cw.visitCGMethod(ACC_PUBLIC, "lazyInit", "()V", null, null);
            mv.visitCode();

            Label do_ret = new Label();
            Label do_monitor_ret = new Label();

            /* An exception thrown while the monitor is held leaves it: the handler exits the
             * monitor and throws the exception again, so that it reaches the caller with its
             * own class and message, as the handler that javac writes for a synchronized
             * block does.  It keeps local 0, this, whose monitor it exits. */
            Label monitorTryStart = new Label();
            Label monitorTryEnd = new Label();
            Label monitorHandler = new Label();
            mv.visitTryCatchBlock(monitorTryStart, monitorTryEnd, monitorHandler, "java/lang/Throwable");

            // Double-checked locking.
            mv.visitVarInsn(ALOAD, 0);
            mv.visitFieldInsn(GETFIELD, rttiClassName, "initFlag", "Ljava/lang/Object;");
            mv.visitJumpInsn(IFNONNULL, do_ret);
            
            mv.visitVarInsn(ALOAD, 0);
            mv.visitInsn(MONITORENTER);
            mv.visitLabel(monitorTryStart);

            mv.visitVarInsn(ALOAD, 0);
            mv.visitFieldInsn(GETFIELD, rttiClassName, "initFlag", "Ljava/lang/Object;");
            mv.visitJumpInsn(IFNONNULL, do_monitor_ret);
           
            HashSet<String> spns = new HashSet<String>();
            for (StaticParam sp : sparams) {
                IdOrOp spn = sp.getName();
                String s = spn.getText();
                spns.add(s);
            }
            
            // Do the initialization.
            // Push all the type parameters
           for (Id extendee : direct_extends_keys) {
                TraitIndex ti = direct_extends.get(extendee);
                List<StaticArg> ti_args = direct_extends_args.get(extendee);
                String extendeeIlk = oprTaggedGenericStemNameSA(extendee, ti_args);

                mv.visitVarInsn(ALOAD, 0); // this ptr for store.
                // invoke factory method for value to store.
                generateTypeReference(mv, rttiClassName, extendee, ti_args, spns);
                mv.visitFieldInsn(PUTFIELD, rttiClassName, extendeeIlk, Naming.RTTI_CONTAINER_DESC);
            }
           
           // Mark as inited.  Just store a self-pointer and be done with it.
           mv.visitVarInsn(ALOAD, 0);
           mv.visitVarInsn(ALOAD, 0);
           mv.visitFieldInsn(PUTFIELD, rttiClassName, "initFlag", "Ljava/lang/Object;");
           
           mv.visitLabel(monitorTryEnd);
           mv.visitLabel(do_monitor_ret);

           mv.visitVarInsn(ALOAD, 0);
           mv.visitInsn(MONITOREXIT);
           
           mv.visitLabel(do_ret);
           mv.visitInsn(RETURN);

           // The exception, on the stack: exit the monitor, and throw it again.
           mv.visitLabel(monitorHandler);
           mv.visitVarInsn(ALOAD, 0);
           mv.visitInsn(MONITOREXIT);
           mv.visitInsn(ATHROW);
           mv.visitMaxs(Naming.ignoredMaxsParameter, Naming.ignoredMaxsParameter);
           mv.visitEnd();
        }
    
        /*
         * methods
         * for each static parameter #N of each type T in transitive_extends,
         * there needs to be a method as"T"#N.  For all non-self types, the
         * method will check lazy_init, and then delegate to the first type
         * in extend_s that has T in its own transitive_extends.  For T=self,
         * return the value of the appropriate static parameter.
         */
        
        /* 
         * First map extends to what they transitively extend for delegation
         * The keys of this map are the members of the extends list;
         * the values, for each car, are those things that further
         * transitively extend that extender.  Each static-parameter-probing
         * method for the type (T) whose RTTI is being generated, will either
         * return a field (static parameter) of T, or will delegate to one
         * of the types extending T.
         */
        HashMap<String, Map<String, Tuple2<TraitIndex,List<StaticArg>>>> transitive_extends_from_extends = 
            new HashMap<String, Map<String, Tuple2<TraitIndex,List<StaticArg>>>>();
        
        for (Map.Entry <Id, TraitIndex> entry : direct_extends.entrySet()) {
            Id te_id = entry.getKey();
            TraitIndex te_ti = entry.getValue();
            HashMap<Id, Tuple2<TraitIndex,List<StaticArg> > >extends_transitive_extends_tmp =
                STypesUtil.allSupertraitsAndStaticArgs(te_ti.ast(), typeAnalyzer);
            
            Tuple2<TraitIndex,List<StaticArg>> te_pair  =
                new Tuple2<TraitIndex,List<StaticArg>>(te_ti, direct_extends_args.get(te_id));
            extends_transitive_extends_tmp.put(te_id, te_pair); // put self in set.
            
            HashMap<String, Tuple2<TraitIndex, List<StaticArg>>> extends_transitive_extends =
                oprTagSupertraitsAndArgs(extends_transitive_extends_tmp);
            
            String te_id_stem = oprTaggedGenericStemNameSA(te_id,
                    direct_extends_args.get(te_id));
            
            transitive_extends_from_extends.put(te_id_stem, extends_transitive_extends);
        }
        
        // Future opt: sort by transitive_extends, use largest as class ancestor
        
        // For each type in extends list, emit forwarding functions (delegates)
        // remove traits from transitive_extends as they are dealt with.
                
        for (Map.Entry <Id, TraitIndex> entry : direct_extends.entrySet()) {
            if (transitive_extends.size() == 0)
                break;
            Id de_id = entry.getKey();
            String de_id_stem = oprTaggedGenericStemNameSA(de_id,
                    direct_extends_args.get(de_id));
            TraitIndex de_ti = entry.getValue();
            
            // iterate over all traits transitively extended by delegate (de_)            
            Map<String, Tuple2<TraitIndex,List<StaticArg>>> extends_transitive_extends =
                transitive_extends_from_extends.get(de_id_stem);
            Set<Map.Entry<String, Tuple2<TraitIndex,List<StaticArg>>>> entryset =
                extends_transitive_extends.entrySet();
            
            for (Map.Entry<String, Tuple2<TraitIndex,List<StaticArg>>> extends_entry :
                entryset) {
                    
                // delegate for extended te_id, if not already done.
                String te_id = extends_entry.getKey();
                if (! transitive_extends_opr_tagged.containsKey(te_id))
                    continue; // already done.
                else
                    transitive_extends_opr_tagged.remove(te_id);

                Tuple2<TraitIndex,List<StaticArg>> te_ti = extends_entry.getValue();
                List<StaticParam> te_sp = te_ti._1.staticParameters();
                
                if (te_sp.size() == 0)
                    continue;  // no static parameters to delegate for.
                
                String te_stem = te_id;
                // emit delegates here
                // asX#number
                int i = Naming.STATIC_PARAMETER_ORIGIN;
                for (StaticParam a_sparam : te_sp) {
                    StaticParamKind spk = a_sparam.getKind();
                    if (spk instanceof KindOp)
                        continue;
                    String method_name =
                       Naming.staticParameterGetterName(te_stem, i);
                    
                    mv = cw.visitCGMethod(ACC_PUBLIC,
                            method_name,
                            Naming.STATIC_PARAMETER_GETTER_SIG, null, null);
                    mv.visitCode();
                    
                    // lazyInit();
                    mv.visitVarInsn(ALOAD, 0);
                    mv.visitMethodInsn(INVOKEVIRTUAL, rttiClassName, "lazyInit", "()V");
                    
                    String delegate_id = null;
                    // invoke delegate -- work in progress here
                    if(direct_extends_opr_tagged.containsKey(te_id) || te_id.equals(name)) {
                       delegate_id = te_id;
                    } else { //need to find a direct extend that extends the trait we're looking for
                        for (String direct_extend_id :
                            direct_extends_opr_tagged.keySet()) {
                            if (transitive_extends_from_extends.get(direct_extend_id).containsKey(te_id)) {
                                delegate_id = direct_extend_id;
                                break;
                            }
                        }
                    }
                    if (delegate_id == null)
                           throw new CompilerError("Could not find directly extended trait that transitively extends" + te_id);
                    
                    mv.visitVarInsn(ALOAD, 0);
                    getExtendeeField(rttiClassName, delegate_id);
                    String extendeeIlk = delegate_id; // NamingCzar.jvmClassForToplevelTypeDecl(delegate_id,"",packageAndClassName);
                    String field_type = Naming.stemClassToRTTIclass(extendeeIlk);
                    mv.visitMethodInsn(INVOKEVIRTUAL, field_type, method_name,
                            Naming.STATIC_PARAMETER_GETTER_SIG);
                    
                    areturnEpilogue();
                    i++;
                }
            }
        }
        cw.dumpClass( rttiClassFileName, xldata);
        cw = prev;
    }


    /**
     * 
     * Convert a map from Id to tuple of TraitIndex and StaticArg into a map
     * from String to tuple, where the String is the opr-tagged name of the
     * supertrait.
     * 
     * @param extends_transitive_extends_tmp
     * @return
     */
    private HashMap<String, Tuple2<TraitIndex, List<StaticArg>>> oprTagSupertraitsAndArgs(
            HashMap<Id, Tuple2<TraitIndex, List<StaticArg>>> extends_transitive_extends_tmp) {
        HashMap<String, Tuple2<TraitIndex,List<StaticArg>>> extends_transitive_extends =
            new HashMap<String, Tuple2<TraitIndex,List<StaticArg>>>();
        
        for (Map.Entry<Id, Tuple2<TraitIndex,List<StaticArg> > > x :
            extends_transitive_extends_tmp.entrySet()) {
            String ete_oper_stem =
                oprTaggedGenericStemNameSA(x.getKey(), x.getValue()._2);
            extends_transitive_extends.put(ete_oper_stem, x.getValue());
        }
        return extends_transitive_extends;
    }


    /**
     * @param stem
     * @param static_args
     * @return
     */
    private String oprTaggedGenericStemNameSA(Id stem, List<StaticArg> static_args) {
        List<String> opr_args = oprsFromStaticArgs(static_args);
        String extendeeIlk = NamingCzar.jvmClassForToplevelTypeDecl(
                                   stem,opr_args,packageAndClassName);
        return extendeeIlk;
    }
    
    private String oprTaggedGenericStemNameKP(Id stem, List<Pair<String,String>> kind_param_list) {
        List<String> opr_args = oprsFromKindParamList(kind_param_list);
        
        String extendeeIlk = NamingCzar.jvmClassForToplevelTypeDecl(
                                   stem,opr_args,packageAndClassName);
        return extendeeIlk;
    }


    /**
     * Finish up a method that returns an Object
     */
    private void areturnEpilogue() {
        InstantiatingClassloader.areturnEpilogue(mv);
    }


    /**
     * Finish up a method that returns void
     */
    private void voidEpilogue() {
        InstantiatingClassloader.voidEpilogue(mv);
    }
    
    
    // Any, as a trait without static arguments: the singleton of its RTTI class
    private void generateAnyTypeReference(CodeGenMethodVisitor mv2, AnyType t,
                                          String rttiClassName, HashSet<String> spns) {
        generateTypeReference(mv2, rttiClassName,
                NodeFactory.makeId(NodeUtil.getSpan(t), WellKnownNames.anyTypeLibrary(), WellKnownNames.anyTypeName),
                Collections.<StaticArg>emptyList(), spns);
    }

    /**
     * 
     * @param mv2
     * @param rttiClassName - the class within which 
     * @param extendee
     * @param ti_args
     * @param spns
     */
    private void generateTypeReference(CodeGenMethodVisitor mv2, 
    								   String rttiClassName, 
    								   Id extendee, 
    								   List<StaticArg> ti_args,
    								   HashSet<String> spns)
    {	
        String extendeeIlk = oprTaggedGenericStemNameSA(extendee, ti_args);
        String field_type = Naming.stemClassToRTTIclass(extendeeIlk);      
        List<String> opr_args = oprsFromStaticArgs(ti_args);
        
        if (ti_args.size() - opr_args.size() == 0) {
            if (spns.contains(extendee.getText())) {
                // reference to a static parameter.  Load from field of same name.
                mv2.visitVarInsn(ALOAD, 0);
                mv2.visitFieldInsn(GETFIELD, rttiClassName, extendee.getText(), Naming.RTTI_CONTAINER_DESC);
            } else {
                // reference to a non-generic type.  Load from whatever.Only
                mv2.visitFieldInsn(GETSTATIC, field_type, Naming.RTTI_SINGLETON, Naming.RTTI_CONTAINER_DESC);                
            }
        } else {
            // invoke field_type.factory(class, args)
            String fact_sig = InstantiatingClassloader.jvmSignatureForNTypes(ti_args.size() - opr_args.size(),
                    Naming.RTTI_CONTAINER_TYPE, Naming.RTTI_CONTAINER_DESC);
//            String fact_sig = InstantiatingClassloader.jvmSignatureForOnePlusNTypes("java/lang/Class",ti_args.size(),
//                    Naming.RTTI_CONTAINER_TYPE, Naming.RTTI_CONTAINER_DESC);
//            mv.visitLdcInsn(org.objectweb.asm.Type.getType(Naming.internalToDesc(extendeeIlk + Naming.LEFT_OXFORD + Naming.RIGHT_OXFORD)));
            
            
            for (StaticArg sta : ti_args) {
                if (sta instanceof TypeArg) {
                    TypeArg sta_ta = (TypeArg) sta;
                    Type t = sta_ta.getTypeArg();
                    if (t instanceof TupleType) {
                        generateTupleTypeReference(mv2, (TupleType) t, rttiClassName, spns);
                        continue;
                    } else if (t instanceof ArrowType) {
                        generateArrowTypeReference(mv2, (ArrowType) t, rttiClassName, spns);
                        continue;
                        
                    } else if (t instanceof SelfType) {
                        
                    } else if (t instanceof TraitType) {
                        generateTraitTypeReference(mv2,(TraitType) t, rttiClassName, spns);
                        continue;

                    } else if (t instanceof VarType) {
                        generateVarTypeReference(mv2,(VarType) t, rttiClassName, spns);
                        continue;

                    } else if (t instanceof BottomType) {
                        
                    } else if (t instanceof AnyType) {
                        generateAnyTypeReference(mv2, (AnyType) t, rttiClassName, spns);
                        continue;

                    } else if (t instanceof AbbreviatedType) {
                        
                    } else {
                        
                    }
                    throw new CompilerError("Only handling some static args of generic types in extends clause");

                } else if (sta instanceof BoolArg) {
                    
                } else if (sta instanceof DimArg) {
                    
                } else if (sta instanceof IntArg) {
                    IntExpr ie = ((IntArg) sta).getIntVal();
                    if (ie instanceof IntRef && spns.contains(((IntRef) ie).getName().getText())) {
                        // a size parameter of this type: its own field, as for a type parameter
                        mv2.visitVarInsn(ALOAD, 0);
                        mv2.visitFieldInsn(GETFIELD, rttiClassName, ((IntRef) ie).getName().getText(), Naming.RTTI_CONTAINER_DESC);
                        continue;
                    } else if (ie instanceof IntBase) {
                        MethodInstantiater.sizeReference(mv2, sta.accept(NamingCzar.spkTagger(null)).getB());
                        continue;
                    } else if (ie instanceof IntBinaryOp && namesOnlySizeParameters(ie, spns)) {
                        computedSizeReference(mv2, sta, ie, rttiClassName);
                        continue;
                    }
                } else if (sta instanceof OpArg) {
                    continue; // skip opr args pushing to factory
                } else if (sta instanceof UnitArg) {
                    
                } else {
                    
                }
                throw new CompilerError("Only emitting RTTI for types right now");
            }
            mv2.visitMethodInsn(INVOKESTATIC, field_type, "factory", fact_sig);

        }
        
    }
    
    /* Whether the size names, besides numerals, only size parameters of the type whose RTTI
       class is written, each of which that class holds in a field of its name. */
    private static boolean namesOnlySizeParameters(IntExpr ie, Set<String> spns) {
        if (ie instanceof IntBase) return true;
        if (ie instanceof IntRef) return spns.contains(((IntRef) ie).getName().getText());
        if (ie instanceof IntBinaryOp)
            return namesOnlySizeParameters(((IntBinaryOp) ie).getLeft(), spns) &&
                   namesOnlySizeParameters(((IntBinaryOp) ie).getRight(), spns);
        return false;
    }

    private static void sizeParameterNames(IntExpr ie, Set<String> names) {
        if (ie instanceof IntRef) names.add(((IntRef) ie).getName().getText());
        else if (ie instanceof IntBinaryOp) {
            sizeParameterNames(((IntBinaryOp) ie).getLeft(), names);
            sizeParameterNames(((IntBinaryOp) ie).getRight(), names);
        }
    }

    /*
     * Pushes the descriptor of a size computed from the sizes of the type whose RTTI class is
     * written, as p r or p + 2 in an extends clause: the size's spelling (NamingCzar), with each
     * size parameter that it names mapped to the text of that parameter's descriptor, which the
     * RTTI class holds in a field of its name, folded by the class loader's size arithmetic
     * (Naming.foldSize), as the loader folds the same spelling in a class's name, and the
     * descriptor of the result (RTTIsize.of).
     */
    private static void computedSizeReference(MethodVisitor mv2, StaticArg sta, IntExpr ie, String rttiClassName) {
        Set<String> names = new java.util.TreeSet<String>();
        sizeParameterNames(ie, names);
        mv2.visitLdcInsn(sta.accept(NamingCzar.spkTagger(null)).getB());
        mv2.visitTypeInsn(NEW, "java/util/HashMap");
        mv2.visitInsn(DUP);
        mv2.visitMethodInsn(INVOKESPECIAL, "java/util/HashMap", "<init>", "()V");
        for (String n : names) {
            mv2.visitInsn(DUP);
            mv2.visitLdcInsn(n);
            mv2.visitVarInsn(ALOAD, 0);
            mv2.visitFieldInsn(GETFIELD, rttiClassName, n, Naming.RTTI_CONTAINER_DESC);
            mv2.visitMethodInsn(INVOKEVIRTUAL, Naming.RTTI_CONTAINER_TYPE, "className", "()Ljava/lang/String;");
            mv2.visitMethodInsn(INVOKEVIRTUAL, "java/util/HashMap", "put",
                                "(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;");
            mv2.visitInsn(POP);
        }
        mv2.visitMethodInsn(INVOKESTATIC, "com/sun/fortress/runtimeSystem/Naming", "foldSize",
                            "(Ljava/lang/String;Ljava/util/Map;)Ljava/lang/String;");
        mv2.visitMethodInsn(INVOKESTATIC, Naming.SIZE_RTTI_CONTAINER_TYPE, Naming.SIZE_RTTI_FACTORY,
                            "(Ljava/lang/String;)" + Naming.RTTI_CONTAINER_DESC);
    }

    // List<Pair<String,String>> kind_param_list
    
    private List<String> oprsFromStaticArgs(List<StaticArg> ti_args) {
        ArrayList<String> al = new ArrayList<String>();
        for (StaticArg sta : ti_args) {
            if (sta instanceof OpArg) {
                OpArg opa = (OpArg) sta;
                al.add(opa.getId().getText());
            } 
        }
        return al;
    }

    private List<String> oprsFromKindParamList(List<Pair<String,String>> kind_param_list) {
        ArrayList<String> al = new ArrayList<String>();
        for (Pair<String,String> kp : kind_param_list) {
            if (kp.getA().equals(Naming.XL_OPR)) {
                al.add(kp.getB());
            } 
        }
        return al;
    }


    /* A tuple static argument: its elements' RTTIs, then its tuple RTTI's factory, in the RTTI
     * class, which MethodInstantiater.rttiReference names through Naming.stemClassToRTTIclass. */
    private void generateTupleTypeReference(CodeGenMethodVisitor mv2, TupleType tt, String rttiClassName, HashSet<String> spns) {
        List<Type> tupleElts = tt.getElements();
        if (tupleElts.size() == 0) {
            // need to get field_type right
            String void_rttic = Naming.stemClassToRTTIclass(NamingCzar.internalFortressVoid);
            mv2.visitFieldInsn(GETSTATIC, void_rttic, Naming.RTTI_SINGLETON, Naming.RTTI_CONTAINER_DESC);
        } else {
            for (Type it : tupleElts)
                generateElementTypeReference(mv2, it, rttiClassName, spns);
            String rttiClass = Naming.stemClassToRTTIclass(Naming.tupleRTTIclass(tupleElts.size()));
            String tupleFactorySig = InstantiatingClassloader.jvmSignatureForNTypes(tupleElts.size(),
                    Naming.RTTI_CONTAINER_TYPE, Naming.RTTI_CONTAINER_DESC);
            mv2.visitMethodInsn(INVOKESTATIC, rttiClass, "factory", tupleFactorySig);
        }
    }

    /* An arrow static argument: the RTTIs of its domain, one type, and its range, then its arrow
     * RTTI's factory, in the RTTI class, named as for a tuple.  The domain of no parameters is
     * the void type and that of several a tuple, as the arrow's name writes it
     * (NamingCzar.makeAnArrowDescriptor), from which MethodInstantiater.rttiReference builds the
     * RTTI of a function value's type. */
    private void generateArrowTypeReference(CodeGenMethodVisitor mv2, ArrowType at, String rttiClassName, HashSet<String> spns) {
        List<Type> arrowTypeParts = new ArrayList<Type>();
        arrowTypeParts.add(at.getDomain());
        arrowTypeParts.add(at.getRange());
        for (Type it : arrowTypeParts)
            generateElementTypeReference(mv2, it, rttiClassName, spns);
        String rttiClass = Naming.stemClassToRTTIclass(Naming.arrowRTTIclass(arrowTypeParts.size()));
        String arrowFactorySig = InstantiatingClassloader.jvmSignatureForNTypes(arrowTypeParts.size(),
                Naming.RTTI_CONTAINER_TYPE, Naming.RTTI_CONTAINER_DESC);
        mv2.visitMethodInsn(INVOKESTATIC, rttiClass, "factory", arrowFactorySig);
    }

    /* An element of a tuple or arrow static argument, built as such a static argument is,
     * a tuple or an arrow among them. */
    private void generateElementTypeReference(CodeGenMethodVisitor mv2, Type it, String rttiClassName, HashSet<String> spns) {
        if (it instanceof TraitType) {
            generateTraitTypeReference(mv2, (TraitType) it, rttiClassName, spns);
        } else if (it instanceof VarType) {
            generateVarTypeReference(mv2, (VarType) it, rttiClassName, spns);
        } else if (it instanceof AnyType) {
            generateAnyTypeReference(mv2, (AnyType) it, rttiClassName, spns);
        } else if (it instanceof TupleType) {
            generateTupleTypeReference(mv2, (TupleType) it, rttiClassName, spns);
        } else if (it instanceof ArrowType) {
            generateArrowTypeReference(mv2, (ArrowType) it, rttiClassName, spns);
        } else {
            throw new CompilerError("Only handling some static args of generic types in extends clause");
        }
    }

    private void generateTraitTypeReference(CodeGenMethodVisitor mv2, TraitType tt, String rttiClassName, HashSet<String> spns) {
        List<StaticArg> tt_sa = tt.getArgs();
        Id tt_id = tt.getName();
        generateTypeReference(mv2, rttiClassName, tt_id,  tt_sa, spns); 
    }
    
    private void generateVarTypeReference(CodeGenMethodVisitor mv2, VarType tt, String rttiClassName, HashSet<String> spns) {
    	Id tt_id = tt.getName();
        generateTypeReference(mv2, rttiClassName, tt_id,  Collections.<StaticArg>emptyList(), spns); 
    }


    /**
     * @param rttiClassName
     * @param extendee
     * 
     * Does NOT expect that rttiRef is on stack; returns value of field.
     */
    private void getExtendeeField(String rttiClassName, String extendeeIlk) {
        // String extendeeIlk = NamingCzar.jvmClassForToplevelTypeDecl(extendee,"",packageAndClassName);
        String field_type = Naming.stemClassToRTTIclass(extendeeIlk);
        //String tyDesc = Naming.internalToDesc(field_type);
        mv.visitVarInsn(ALOAD, 0);
        //mv.visitFieldInsn(GETFIELD, rttiClassName, extendeeIlk, tyDesc);
        mv.visitFieldInsn(GETFIELD, rttiClassName, extendeeIlk, Naming.RTTI_CONTAINER_DESC);
        mv.visitTypeInsn(CHECKCAST, field_type);
    }

    /**
     * @param rttiClassName
     * @param extendee
     * 
     * Expects rttiRef and fieldvalue are on stack already, consumes both.
     */
    private void putExtendeeField(String rttiClassName, Id extendee) {
        String extendeeIlk = NamingCzar.jvmClassForToplevelTypeDecl(extendee,"",packageAndClassName);
//        String field_type = Naming.stemClassToRTTIclass(extendeeIlk);
//        String tyDesc = Naming.internalToDesc( field_type );
//        mv.visitFieldInsn(PUTFIELD, rttiClassName, extendeeIlk, tyDesc);
        mv.visitFieldInsn(PUTFIELD, rttiClassName, extendeeIlk, Naming.RTTI_CONTAINER_DESC);
    }

    public void forVarDecl(VarDecl v) {
        // Assumption: we already dealt with this VarDecl in pre-pass.
        // Therefore we can just skip it.
        debug("forVarDecl ",v," should have been seen during pre-pass.");
    }

    /** Supposed to be called with nested codegen context. */
    private void generateVarDeclInnerClass(VarDecl x, String classFile, Type ty, final Expr exp,
                                           boolean isMutable) {
        final CodeGen cg = this;
        generateVarDeclInnerClass(x, classFile, ty, isMutable,
                                  new Runnable() { public void run() { exp.accept(cg); } });
    }

    /** Supposed to be called with nested codegen context.  pushValue emits
     *  the code that leaves the variable's value on the stack. */
    private void generateVarDeclInnerClass(VarDecl x, String classFile, Type ty,
                                           boolean isMutable, Runnable pushValue) {
        String tyName = NamingCzar.jvmTypeDesc(ty, thisApi(), Flatten.Role.CLASS);
        // A mutable variable's singleton field holds a MutableFValue cell and
        // the value lives in the cell, so the field is written only here in
        // <clinit> and stays final (VarCodeGen.MutableStaticBinding).
        String fieldDesc = isMutable
            ? NamingCzar.descFortressMutableFValueInternal
            : NamingCzar.jvmTypeDesc(ty, thisApi(), Flatten.Role.FIELD);
        int fieldAccess = ACC_PUBLIC + ACC_STATIC + ACC_FINAL;
        cw = new CodeGenClassWriter(ClassWriter.COMPUTE_FRAMES, cw);
        cw.visitSource(NodeUtil.getSpan(x).begin.getFileName(), null);
        cw.visit( InstantiatingClassloader.JVM_BYTECODE_VERSION, ACC_PUBLIC + ACC_SUPER + ACC_FINAL,
                  classFile, null, NamingCzar.internalSingleton, null );
        cw.visitField(fieldAccess,
                      NamingCzar.SINGLETON_FIELD_NAME, fieldDesc, null, null);
        mv = cw.visitCGMethod(ACC_STATIC,
                            "<clinit>", Naming.voidToVoid, null, null);
        pushValue.run();
        // Might condition cast-to on inequality of static types
        if (tyName.startsWith(Naming.TUPLE_OX) ||
                tyName.startsWith(Naming.ARROW_OX)   ) {
            InstantiatingClassloader.generalizedCastTo(mv, tyName);
        }
        if (isMutable) {
            mv.visitMethodInsn(INVOKESTATIC,
                               NamingCzar.internalFortressMutableFValue,
                               "make",
                               "(" + NamingCzar.descFortressAny + ")" +
                               NamingCzar.descFortressMutableFValueInternal);
        }
        mv.visitFieldInsn(PUTSTATIC, classFile,
                          NamingCzar.SINGLETON_FIELD_NAME, fieldDesc);
        voidEpilogue();
        cw.dumpClass( classFile );
    }

    private void forVarDeclPrePass(VarDecl v) {
        List<LValue> lhs = v.getLhs();
        Option<Expr> oinit = v.getInit();
        if (!oinit.isSome()) {
            debug("VarDecl ", v, " skipping abs var decl.");
            return;
        }
        if (lhs.size() != 1) {
            forTupleVarDeclPrePass(v);
            return;
        }
        LValue lv = lhs.get(0);
        Id var = lv.getName();
        Type ty = (Type)lv.getIdType().unwrap();
        Expr exp = oinit.unwrap();
        boolean isMutable = lv.isMutable();
        String classFile = NamingCzar.jvmClassForToplevelDecl(var, packageAndClassName);
        debug("VarDeclPrePass ", var, " : ", ty, " = ", exp);
        new CodeGen(this).generateVarDeclInnerClass(v, classFile, ty, exp, isMutable);
    }

    /** A name of a tuple binding written as the wildcard _, which binds
     *  nothing. */
    private static boolean isWildcard(LValue lv) {
        return NodeUtil.isUnderscore(lv.getName());
    }

    /** The class of the hidden variable that holds the value of a top-level
     *  tuple binding's right side, or null where every name is a wildcard.
     *  It is named after the binding's first name, which no other
     *  declaration of the component has, behind a prefix that no Fortress
     *  identifier has. */
    private String tupleVarDeclHolderClass(VarDecl v) {
        for (LValue lv : v.getLhs()) {
            if (!isWildcard(lv))
                return NamingCzar.makeInnerClassName(packageAndClassName,
                        "tuple$" + lv.getName().getText());
        }
        return null;
    }

    /** A top-level binding of several names to one right side, as
     *  (a, b) = e.  The right side is the value of one hidden top-level
     *  variable of its tuple type, so it is evaluated once, when the first
     *  of the names is read; each name is a top-level variable like any
     *  other, whose initializer takes its element out of that value. */
    private void forTupleVarDeclPrePass(VarDecl v) {
        List<LValue> lhs = v.getLhs();
        Expr exp = v.getInit().unwrap();
        Option<Type> oty = exp.getInfo().getExprType();
        if (!oty.isSome() || !(oty.unwrap() instanceof TupleType) ||
                ((TupleType) oty.unwrap()).getElements().size() != lhs.size()) {
            throw sayWhat(v, "VarDecl "+v+" binds "+lhs.size()+
                          " names to a right side that is no tuple of as many elements.");
        }
        TupleType tupleTy = (TupleType) oty.unwrap();
        final String holderClass = tupleVarDeclHolderClass(v);
        if (holderClass == null) {
            debug("VarDecl ", v, " binds no name.");
            return;
        }
        final String holderDesc = NamingCzar.jvmTypeDesc(tupleTy, thisApi(), Flatten.Role.FIELD);
        final String tupleDesc = NamingCzar.makeTupleDescriptor(tupleTy, thisApi(), false);
        String[] elementTypeDescs = NamingCzar.makeTupleElementDescriptors(tupleTy, thisApi());
        debug("VarDeclPrePass tuple ", lhs, " : ", tupleTy, " = ", exp);
        new CodeGen(this).generateVarDeclInnerClass(v, holderClass, tupleTy, exp, false);
        for (int i = 0; i < lhs.size(); i++) {
            LValue lv = lhs.get(i);
            if (isWildcard(lv)) continue;
            Id var = lv.getName();
            Type ty = (Type)lv.getIdType().unwrap();
            String classFile = NamingCzar.jvmClassForToplevelDecl(var, packageAndClassName);
            final String getter = InstantiatingClassloader.TUPLE_TYPED_ELT_PFX + (Naming.TUPLE_ORIGIN + i);
            final String getterDesc = "()" + Naming.internalToDesc(elementTypeDescs[i]);
            final CodeGen cg = new CodeGen(this);
            cg.generateVarDeclInnerClass(v, classFile, ty, lv.isMutable(), new Runnable() {
                public void run() {
                    cg.mv.visitFieldInsn(GETSTATIC, holderClass,
                                         NamingCzar.SINGLETON_FIELD_NAME, holderDesc);
                    cg.mv.visitMethodInsn(INVOKEINTERFACE, tupleDesc, getter, getterDesc);
                }
            });
        }
    }

    /** The binding for a top-level variable, registered for the whole component
     *  before any initializer is generated.  Declarations that
     *  forVarDeclPrePass does not generate a class for are skipped here. */
    private void addTopLevelVarBinding(VarDecl v) {
        if (!v.getInit().isSome()) {
            return;
        }
        boolean tupled = v.getLhs().size() != 1;
        for (LValue lv : v.getLhs()) {
            if (tupled && isWildcard(lv)) continue;
            addTopLevelVarBinding(lv);
        }
    }

    private void addTopLevelVarBinding(LValue lv) {
        Id var = lv.getName();
        Type ty = (Type)lv.getIdType().unwrap();
        String classFile = NamingCzar.jvmClassForToplevelDecl(var, packageAndClassName);
        addStaticVar(
            lv.isMutable()
                ? new VarCodeGen.MutableStaticBinding(var, ty, classFile,
                                                      NamingCzar.SINGLETON_FIELD_NAME, thisApi())
                : new VarCodeGen.StaticBinding(var, ty, classFile,
                                               NamingCzar.SINGLETON_FIELD_NAME,
                                               NamingCzar.jvmTypeDesc(ty, thisApi(), Flatten.Role.FIELD)));
    }

    /** Whether an imported top-level variable is declared mutable by the api
     *  that declares it.  A mutable variable's singleton field holds a
     *  MutableFValue cell rather than the value (generateVarDeclInnerClass),
     *  so a reference to it needs the matching binding -- the same
     *  distinction addTopLevelVarBinding makes for a variable this component
     *  declares itself. */
    private boolean importedVarIsMutable(Id id) {
        Option<APIName> oapi = id.getApiName();
        if (!oapi.isSome()) return false;
        ApiIndex ai = env.apis().get(oapi.unwrap());
        if (ai == null) return false;
        Variable var = ai.variables().get(NodeFactory.makeLocalId(id));
        return var != null && var.mutable();
    }

    /**
     * A nat or int static parameter read as a value: the checker types it
     * ZZ32 (KindEnv.getType), and it is neither a local, nor api-qualified,
     * nor a top-level variable of this component.
     */
    private boolean isSizeInValuePosition(VarRef v, Id id) {
        if (id.getApiName().isSome()) return false;
        if (ci.variables().containsKey(id)) return false;
        Option<Type> ot = NodeUtil.getExprType(v);
        return ot.isSome() && ot.unwrap() instanceof TraitType &&
            ((TraitType) ot.unwrap()).getName().getText().equals("ZZ32") &&
            ((TraitType) ot.unwrap()).getArgs().isEmpty();
    }

    public void forVarRef(VarRef v) {
        List<StaticArg> lsargs = v.getStaticArgs();
        Id id = v.getVarId();
        VarCodeGen vcg = getLocalVarOrNull(id, lsargs);
        if (vcg == null && isSizeInValuePosition(v, id)) {
            // The loader replaces CONST.Nat.<size> by the IntLiteral of the
            // instantiated number (MethodInstantiater.visitMethodInsn); a size
            // used as a value is a ZZ32.
            addLineNumberInfo(v);
            String loadNat = Naming.opForString(Naming.natMethod,
                    Naming.LEFT_OXFORD + id.getText() + Naming.RIGHT_OXFORD);
            mv.visitMethodInsn(INVOKESTATIC, Naming.magicInterpClass, loadNat,
                    "()" + NamingCzar.descFortressZZ32);
            return;
        }
        if (vcg == null) {
            debug("forVarRef fresh import ", v);
            Type ty = NodeUtil.getExprType(v).unwrap();
            ty = typeAnalyzer.normalize(ty);
            /* A built-in number object is no singleton (forObjectDeclPrePass): its class has
               no field that holds a sole value, so its name is not compiled as a value. */
            if (ty instanceof TraitType && NamingCzar.payloadObjectClass(ty, thisApi()) != null &&
                ((TraitType) ty).getName().getText().equals(id.getText()))
                throw sayWhat(v, "Can't compile the number type " + id.getText() + " as a value yet");
            /* TODO if ty is an intersection type,
             * need to be sure it really is normalized.
             * Because of bugs in static analysis, it is not.
             * For now, defer normalization till run time.
             */
            /* The field that the declaring component writes, a tuple boxed in it
               (generateVarDeclInnerClass). */
            String tyDesc = NamingCzar.jvmTypeDesc(ty, thisApi(), Flatten.Role.FIELD);
            String className = NamingCzar.jvmClassForToplevelDecl(id, packageAndClassName);
            if (importedVarIsMutable(id)) {
                vcg = new VarCodeGen.MutableStaticBinding(id, ty, className,
                                                          NamingCzar.SINGLETON_FIELD_NAME, thisApi());
            } else {
                vcg = new VarCodeGen.StaticBinding(id, lsargs, ty,
                                                   className,
                                                   NamingCzar.SINGLETON_FIELD_NAME, tyDesc);
            }
            addStaticVar(vcg);


        }
        addLineNumberInfo(v);
        debug("forVarRef ", v , " Value = ", vcg);
        String static_args = NamingCzar.instantiatedGenericDecoration(lsargs, thisApi());
        vcg.pushValue(mv, static_args);
        convertNumber(v, vcg);
    }

    private void pushVoid() {
        pushVoid(mv);
    }

    /* The same, in the method that m writes. */
    private static void pushVoid(MethodVisitor m) {
        m.visitMethodInsn(INVOKESTATIC, NamingCzar.internalFortressVoid, NamingCzar.make,
                           Naming.makeMethodDesc("", NamingCzar.descFortressVoid));
    }

    public void forVoidLiteralExpr(VoidLiteralExpr x) {
        debug("forVoidLiteral ", x);
        addLineNumberInfo(x);
        pushVoid();
    }
    
    public void forWhile(While x) {
        GeneratorClause testExpr = x.getTestExpr();
        Do body = x.getBody();

        org.objectweb.asm.Label start = new org.objectweb.asm.Label();
        org.objectweb.asm.Label done = new org.objectweb.asm.Label();
        
        // Run the test, if it true, run the body and go back to the
        // start, if it's not, jump to done.
        mv.visitLabel(start);
        
        testExpr.getInit().accept(this);
        mv.visitMethodInsn(INVOKEVIRTUAL,
                           NamingCzar.internalFortressBoolean, "getValue",
                           Naming.makeMethodDesc("", NamingCzar.descBoolean));
        mv.visitJumpInsn(IFEQ, done);

        body.accept(this);
        mv.visitInsn(POP);
        mv.visitJumpInsn(GOTO, start);
        
        mv.visitLabel(done);
        pushVoid();
    }
    
    /*
     * Whether the static argument x names a static parameter of the code that holds the call:
     * a type variable or a size by its name, anywhere in it, also inside a tuple or an arrow
     * type, as the receiver's Indexed[\(ZZ32,T),ZZ32\] of a call in a method of the trait
     * ReadableArray1[\T,b0,s0\].  The call's string of static arguments is then made when the
     * class loader instantiates the code (Naming.hashMethod, RTHelpers.symbolicLdc), and not
     * written as a constant that names the parameter.
     */
    private static final F<StaticArg, Boolean> isSymbolic = new F<StaticArg, Boolean>() {

        @Override
        public Boolean apply(StaticArg x) {
            if (x instanceof TypeArg || x instanceof IntArg) {
                final boolean[] found = { false };
                x.accept(new com.sun.fortress.nodes.NodeDepthFirstVisitor_void() {
                    @Override public void forVarType(VarType v) { found[0] = true; }
                    @Override public void forIntRef(IntRef r) { found[0] = true; }
                });
                return found[0];
            }
            return Boolean.FALSE;
        }
        
    };
    
    /*
     * A type assumption, e asif T (type-annotation.tex, section "Type Assumption").
     * At a call that it fixes, the call runs the declaration that T gives;
     * elsewhere it is the value of e, at T's type.
     */

    private static final String ASSUMPTION_PARTIAL_CALL =
        "Can't compile a dispatched call whose arguments are not all type assumptions";

    private static final String ASSUMPTION_GENERIC_METHOD =
        "Can't compile a type assumption at the receiver of a generic method yet";

    /* The arguments of the call whose callee forFunctionalRef emits next; set by its caller. */
    private List<Expr> callArgsForAssumption = null;

    public void forAsIfExpr(AsIfExpr x) {
        Expr e = x.getExpr();
        e.accept(this);
        conditionallyCastParameter(e, x.getAnnType());
    }

    private static List<Expr> callArgList(Expr arg) {
        if (arg instanceof TupleExpr)
            return ((TupleExpr) arg).getExprs();
        if (arg instanceof VoidLiteralExpr)
            return Collections.<Expr>emptyList();
        return Collections.singletonList(arg);
    }

    private static int assumptionCount(List<Expr> args) {
        int n = 0;
        for (Expr a : args)
            if (a instanceof AsIfExpr) n++;
        return n;
    }

    /* The parameters of a JVM signature without its result, as "(...)". */
    private static String sigParams(String sig) {
        return sig.substring(0, sig.indexOf(')') + 1);
    }

    /* The trait that an assumption names, or null where it names no trait. */
    private TraitType assumedTrait(AsIfExpr x) {
        Type t = x.getAnnType();
        if (!(t instanceof TraitType)) return null;
        TraitType tt = (TraitType) t;
        if (!(typeAnalyzer.typeCons(tt.getName()).ast() instanceof TraitDecl)) return null;
        return tt;
    }

    /* The methods that trait t has or inherits under name, at self position selfIndex. */
    private List<scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>
        methodsNamed(TraitType t, IdOrOp name, int selfIndex) {
        List<scala.Tuple3<Functional, StaticTypeReplacer, TraitType>> result =
            new ArrayList<scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>();
        Relation<IdOrOpOrAnonymousName, scala.Tuple3<Functional, StaticTypeReplacer, TraitType>> all =
            STypesUtil.allMethodsNotIdenticallyCovered(t, typeAnalyzer);
        String text = name.getText();
        for (edu.rice.cs.plt.tuple.Pair<IdOrOpOrAnonymousName, scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>
                 assoc : all) {
            Functional fnl = assoc.second()._1();
            if (!(fnl instanceof HasSelfType)) continue;
            if (((HasSelfType) fnl).selfPosition() != selfIndex) continue;
            IdOrOpOrAnonymousName n = fnl.name();
            if (n instanceof IdOrOp && ((IdOrOp) n).getText().equals(text))
                result.add(assoc.second());
        }
        return result;
    }

    /* The JVM signature of the static body that a trait's springboard holds, self first. */
    private String staticBodySig(scala.Tuple3<Functional, StaticTypeReplacer, TraitType> m) {
        Functional fnl = m._1();
        StaticTypeReplacer inst = m._2();
        TraitType declaring = m._3();
        IdOrOp name = (IdOrOp) fnl.name();
        Type ret = fnl.getReturnType().unwrap();
        Type params = NodeUtil.getParamType(fnl.parameters(), NodeUtil.getSpan(name));
        if (inst != null) {
            ret = inst.replaceIn(ret);
            params = inst.replaceIn(params);
        }
        String sig = NamingCzar.jvmSignatureFor(params,
                NamingCzar.jvmTypeDesc(ret, component.getName(), Flatten.Role.RESULT), 0, declaring, component.getName());
        int selfIndex = ((HasSelfType) fnl).selfPosition();
        if (selfIndex != Naming.NO_SELF)
            sig = Naming.removeNthSigParameter(sig, selfIndex + 1);
        return sig;
    }

    /*
     * Emits the static call of the body that trait t gives the method named name,
     * declared in t or inherited by it, for a call whose parameters other than self
     * have the JVM signature callParams; self and the arguments are on the stack, self first.
     * Answers false, emitting nothing, where t gives the method no body.
     */
    private boolean emitBodyGivenBy(ASTNode x, TraitType t, IdOrOp name, int selfIndex, String callParams) {
        List<scala.Tuple3<Functional, StaticTypeReplacer, TraitType>> found =
            new ArrayList<scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>();
        boolean anyBody = false;
        for (scala.Tuple3<Functional, StaticTypeReplacer, TraitType> m : methodsNamed(t, name, selfIndex)) {
            if (!hasBodyInItsTrait(m._1(), m._3())) continue;
            anyBody = true;
            String sig = staticBodySig(m);
            if (sigParams(Naming.removeNthSigParameter(sig, 0)).equals(callParams))
                found.add(m);
        }
        if (found.isEmpty()) {
            if (anyBody)
                throw sayWhat(x, "Can't find the body that " + t + " gives " + name.getText() + " at " + callParams);
            return false;
        }
        /* The most specific body: the one whose trait lies below every other's. */
        scala.Tuple3<Functional, StaticTypeReplacer, TraitType> best = found.get(0);
        for (scala.Tuple3<Functional, StaticTypeReplacer, TraitType> m : found)
            if (typeAnalyzer.lteq(m._3(), best._3())) best = m;
        String owner = NamingCzar.jvmTypeDesc(best._3(), component.getName(), Flatten.Role.INTERFACE) + NamingCzar.springBoard;
        String mname = Naming.fmDottedName(singleName(best._1().name()), selfIndex);
        addLineNumberInfo(x);
        mv.visitMethodInsn(INVOKESTATIC, owner, mname, staticBodySig(best));
        return true;
    }

    /* Whether trait t has more than one method named name at self position selfIndex. */
    private boolean methodIsOverloaded(TraitType t, IdOrOp name, int selfIndex) {
        return methodsNamed(t, name, selfIndex).size() > 1;
    }

    /*
     * A dotted call whose receiver is an assumption, (e asif T).m(args): the body that T
     * gives m, called with the value as self.  Answers false where it emits nothing.
     */
    private boolean assumedReceiverCall(MethodInvocation x, AsIfExpr obj, Type domain_type, Type range_type) {
        TraitType t = assumedTrait(obj);
        if (t == null) return false;
        IdOrOp method = x.getMethod();
        List<Expr> args = callArgList(x.getArg());
        if (assumptionCount(args) != args.size() && methodIsOverloaded(t, method, Naming.NO_SELF))
            throw sayWhat(x, ASSUMPTION_PARTIAL_CALL);
        String callParams = sigParams(NamingCzar.jvmSignatureFor(domain_type, range_type, thisApi()));
        boolean hasBody = false;
        for (scala.Tuple3<Functional, StaticTypeReplacer, TraitType> m : methodsNamed(t, method, Naming.NO_SELF))
            if (hasBodyInItsTrait(m._1(), m._3())) hasBody = true;
        if (!hasBody) return false;
        obj.accept(this);
        evalArg(x, domain_type, x.getArg());
        return emitBodyGivenBy(x, t, method, Naming.NO_SELF, callParams);
    }

    /*
     * A call of a function or functional method with an assumption among its arguments,
     * whose arguments are on the stack.  Answers true where it emitted the call.
     */
    private boolean assumedArgumentsCall(FunctionalRef x, ArrowType arrow, String pkgClass, String theFunction,
                                         List<Expr> args, boolean generic) {
        int assumed = assumptionCount(args);
        if (assumed == 0) return false;
        boolean all = assumed == args.size();
        Option<MethodInfo> omi = arrow.getMethodInfo();
        if (omi.isSome()) {
            /* A functional method: dispatched on self, and on the others where it is overloaded. */
            if (!all) throw sayWhat(x, ASSUMPTION_PARTIAL_CALL);
            int selfIndex = omi.unwrap().getSelfPosition();
            if (selfIndex != 0)
                throw sayWhat(x, "Can't compile a type assumption at a functional method whose self is not its first parameter yet");
            TraitType t = assumedTrait((AsIfExpr) args.get(0));
            if (t == null) return false;
            String sig = NamingCzar.jvmSignatureFor(arrow.getDomain(), arrow.getRange(), thisApi());
            String callParams = sigParams(Naming.removeNthSigParameter(sig, selfIndex));
            return emitBodyGivenBy(x, t, x.getOriginalName(), selfIndex, callParams);
        }
        IdOrOp n = x.getNames().get(0);
        if (n.getApiName().isSome()) {
            ApiIndex ai = env.api(n.getApiName().unwrap());
            if (ai.functions().matchFirst(NodeFactory.makeLocalIdOrOp(n)).size() > 1)
                throw sayWhat(x, "Can't compile a type assumption at a call of an overloaded function of another component yet");
            return false;
        }
        if (generic) {
            refuseGenericAssumption(x);
            return false;
        }
        Pair<String, String> method_and_signature = resolveMethodAndSignature(x, arrow, theFunction);
        String mname = method_and_signature.first();
        String sig = method_and_signature.second();
        boolean overloaded = topLevelOverloadedNamesAndSigs.takes(NamingCzar.OverloadNames.method(mname, sig));
        if (!overloaded)
            return false; // a call of one declaration, which no argument's type changes
        if (!all) {
            partiallyAssumedCall(x, pkgClass, mname, NamingCzar.ownName(mname, overloaded), sig, args);
            return true;
        }
        /* Every argument's type is known: call the declaration that the checker resolved, not its dispatch. */
        addLineNumberInfo(x);
        mv.visitMethodInsn(INVOKESTATIC, pkgClass, NamingCzar.ownName(mname, overloaded), sig);
        return true;
    }

    private static final String ASSUMPTION_PARTIAL_GENERIC =
        "Can't compile a type assumption at some arguments but not all of a call that a generic declaration can take yet";

    /*
     * A call of an overloaded function of this component with an assumption at
     * some of its arguments and not at the others, whose arguments are on the
     * stack; mname and sig name the declaration that the checker resolved, and
     * ownMname its own method, apart from the dispatch method mname.  The
     * call reaches the declarations that take each assumed argument at its
     * assumed type and that the others' static types do not exclude, and it
     * chooses among them by the others' run-time types, as walk does
     * (OverloadSet.membersUnderAssumptions).  One reached, the call runs it;
     * every declaration that the resolved one's dispatch method holds, it runs
     * that method; else a dispatch method among them alone, in a class of its own,
     * refused where one of them is a functional method, whose arm calls it through
     * its receiver, which dispatches again on every argument's run-time type.
     */
    private void partiallyAssumedCall(FunctionalRef x, String pkgClass, String mname, String ownMname,
                                      String sig, List<Expr> args) {
        OverloadSet os = topLevelOverloadSet(mname, args.size());
        OverloadSet.TaggedFunctionName resolved = os == null ? null : os.memberWithSignature(sig);
        if (resolved == null) throw sayWhat(x, ASSUMPTION_PARTIAL_CALL);
        List<Type> assumed = new ArrayList<Type>();
        List<Type> others = new ArrayList<Type>();
        for (Expr a : args) {
            if (a instanceof AsIfExpr) {
                assumed.add(((AsIfExpr) a).getAnnType());
                others.add(null);
            } else {
                Option<Type> t = a.getInfo().getExprType();
                assumed.add(null);
                others.add(t.isSome() ? t.unwrap() : null);
            }
        }
        Set<OverloadSet.TaggedFunctionName> reached = os.membersUnderAssumptions(resolved, assumed, others);
        if (reached == null) throw sayWhat(x, ASSUMPTION_PARTIAL_GENERIC);
        addLineNumberInfo(x);
        if (reached.size() == 1) {
            mv.visitMethodInsn(INVOKESTATIC, pkgClass, ownMname, sig);
        } else if (reached.equals(os.membersAtOrBelow(resolved))) {
            mv.visitMethodInsn(INVOKESTATIC, pkgClass, mname, sig);
        } else {
            for (OverloadSet.TaggedFunctionName f : reached)
                if (f.getF() instanceof FunctionalMethod) throw sayWhat(x, ASSUMPTION_PARTIAL_CALL);
            /* Named as a function expression's class is, by the call's span (NamingCzar.gensymArrowClassName). */
            String base = pkgClass + "$asif@" + NodeUtil.getSpan(x).toStringWithoutFiles();
            String owner = base;
            for (int k = 2; !closureClassNames.add(owner); k++)
                owner = base + "#" + k;
            CodeGenClassWriter dcw = new CodeGenClassWriter(ClassWriter.COMPUTE_FRAMES, cw);
            dcw.visitSource(NodeUtil.getSpan(x).begin.getFileName(), null);
            dcw.visit(InstantiatingClassloader.JVM_BYTECODE_VERSION, ACC_PUBLIC + ACC_SUPER + ACC_FINAL,
                      owner, null, NamingCzar.internalObject, null);
            os.generateDispatchAmong(reached, resolved, mname, dcw);
            dcw.dumpClass(owner);
            mv.visitMethodInsn(INVOKESTATIC, owner, mname, sig);
        }
    }

    /* This component's overload set of the name mname at n parameters, split, or null where it has none. */
    private OverloadSet topLevelOverloadSet(String mname, int n) {
        for (Map.Entry<IdOrOpOrAnonymousName, MultiMap<Integer, Functional>> e : topLevelOverloads.entrySet()) {
            if (!e.getKey().stringName().equals(mname)) continue;
            Set<Functional> fs = e.getValue().get(n);
            if (fs == null) return null;
            OverloadSet os = OverloadSet.localFactory.make(thisApi(), e.getKey(), typeAnalyzer, fs, n);
            os.split(true);
            return os;
        }
        return null;
    }

    /*
     * A generic function or functional method called with an assumption among its arguments:
     * refused where the call dispatches, since the closure that it calls dispatches again.
     */
    private void refuseGenericAssumption(FunctionalRef x) {
        Option<Type> ot = x.getInfo().getExprType();
        if (ot.isSome() && ot.unwrap() instanceof ArrowType &&
            ((ArrowType) ot.unwrap()).getMethodInfo().isSome())
            throw sayWhat(x, ASSUMPTION_GENERIC_METHOD);
        IdOrOp n = x.getNames().get(0);
        Relation<IdOrOpOrAnonymousName, Function> fns =
            n.getApiName().isSome() ? env.api(n.getApiName().unwrap()).functions() : ci.functions();
        if (x.getNames().size() > 1 || fns.matchFirst(NodeFactory.makeLocalIdOrOp(x.getOriginalName())).size() > 1)
            throw sayWhat(x, "Can't compile a type assumption at a call of an overloaded generic function yet");
    }

    public void forMethodInvocation(MethodInvocation x) {
        debug("forMethodInvocation ", x,
              " obj = ", x.getObj(),
              " method = ", x.getMethod(),
              " static args = ", x.getStaticArgs(),
              " args = ", x.getArg(),
              " overloading type = " + x.getOverloadingType());
        IdOrOp method = x.getMethod();
        Expr obj = x.getObj();
        List<StaticArg> method_sargs = x.getStaticArgs();
        Expr arg = x.getArg();

        Option<Type> mt = x.getOverloadingType();
        Type domain_type;
        Type range_type;
        if ((mt.isSome())) {
            ArrowType sigtype = (ArrowType) mt.unwrap();
            domain_type = sigtype.getDomain();
            range_type = sigtype.getRange();
        } else {
            // A call without the checker's arrow, which no getter's or setter's
            // call is: the desugarer rewrites a compound assignment to a field
            // before the checker (PreTypeCheckDesugarer.desugarComponent), so its
            // read is a field read with its getter's arrow.  Typed by the
            // argument's and the call's own static types.
            domain_type = exprType(arg);
            range_type = exprType(x);
        }

        Type receiverType = exprType(obj);
        receiverType = sanitizePossibleStupidIntersectionType(receiverType);
        /* An intersection that none of its conjuncts lies below: the call goes to the
           method's owner among the conjuncts, and the receiver is cast to it. */
        TraitType receiverCast = null;
        if (receiverType instanceof IntersectionType) {
            receiverCast = intersectionMethodOwner(x, (IntersectionType) receiverType, method, mt);
            receiverType = receiverCast;
        }
        /* A type variable: the call goes to the method's owner among the variable's
           bounds, and the receiver is cast to it.  Where only a trait that names a
           where-clause variable has the method, no class has the owner's name: the call goes
           to the variable's own class, which inherits the method, and nothing is cast. */
        VarType receiverVariable = null;
        if (receiverType instanceof VarType) {
            TraitType owner = typeVariableMethodOwner(x, (VarType) receiverType, method, mt);
            if (namesWhereVariable(owner))
                receiverVariable = (VarType) receiverType;
            else
                receiverCast = owner;
            receiverType = owner;
        }
//        if (!(receiverType instanceof TraitType)) {
//            throw sayWhat(x, "receiver type "+receiverType+" is not TraitType in " + x);
//        }

        int savedParamCount = paramCount;
        try {
            
            if (method_sargs.size() > 0) {
                if (obj instanceof AsIfExpr && assumedTrait((AsIfExpr) obj) != null)
                    throw sayWhat(x, ASSUMPTION_GENERIC_METHOD);
                /* The closure's arrow names the trait that has the method. */
                if (receiverVariable != null)
                    throw sayWhat(x, "Can't compile a call of a generic method that only a trait at a where-clause variable declares yet");
                /* Have to emit some interesting code.
                 * 
                 * Want to call object.methodnameSCHEMA
                 * to obtain an object, which we then cast to
                 * an appropriate arrow type (with an explicit leading SELF,
                 * using our static type) which we then invoke.
                 * 
                 * Must pass in a long constant that is the hashcode
                 * (but it could just be a random number, our "hashcode" is the
                 * one that is used everywhere)
                 * 
                 * Must pass in a string correctly describing our static args.
                 * 
                 * The convention for the string must agree with
                 * InstantiatingClassloader.findGenericMethodClosure
                 */
                
                /*
                 * We will be casting to a particular arrow type;
                 * we need to pass in the receiver type (the prepended first
                 * parameter for the arrow type) to be sure that we get back
                 * exactly the right sort of closure.  There is a variance
                 * problem here: if object extends trait, note that
                 * 
                 * object -> result is NOT a subtype of trait -> result.
                 * 
                 * Contravariance bites us here.
                 */
                StaticArg receiverStaticArg = NodeFactory.makeTypeArg(receiverType);
                List<StaticArg> prepended_method_sargs = Useful.prepend(receiverStaticArg, method_sargs);
                
                boolean anySymbolic = Useful.orReduction(prepended_method_sargs, isSymbolic);
                
                boolean one_parameter = genericMethodTakesOneParameter(receiverType, method,
                        method_sargs.size(), domain_type);
                Type prepended_domain = receiverPrependedDomainType(
                        receiverType, domain_type, one_parameter);
                
                // DRC-WIP
                
                String string_sargs = NamingCzar.instantiatedGenericDecoration(prepended_method_sargs, thisApi());
                              
                // assumption -- Schema had better be here.
                Type overloading_schema = x.getOverloadingSchema().unwrap();
                
                TraitType rt_tt = ((TraitType)receiverType);
                List<StaticArg> rt_args = rt_tt.getArgs();
                
                if (false && rt_args.size() > 0) {
                    // patch linked to use of HEAVY_X in generic method names -- protect the tvars from rewriting.
                    /* 
                     * Must check overloading schema for enclosing trait args.
                     */
                    Map<Id, TypeConsIndex> citc = ci.typeConses();
                    TypeConsIndex tci = citc.get(rt_tt.getName());
                    TraitObjectDecl tod = (TraitObjectDecl) tci.ast();
                    List<StaticParam> rt_params = tod.getHeader().getStaticParams();
                    StaticTypeReplacer str = new StaticTypeReplacer(rt_params, rt_args);
                    overloading_schema = str.replaceIn(overloading_schema);
                }
                
                String methodName = genericMethodFinderName(receiverType, method, method_sargs.size(),
                        NamingCzar.genericMethodName(method, (ArrowType) overloading_schema, thisApi()));

                // Evaluate the object
                obj.accept(this);
                castReceiver(receiverCast, receiverType);
                
                String castToArrowType = emitFindGenericMethodClosure(
                        methodName, receiverType, prepended_domain, range_type,
                        string_sargs, anySymbolic);

                // evaluate args
                if (one_parameter && domain_type instanceof TupleType)
                    pushTupleBoxed(arg, domain_type);
                else
                    evalArg(x, domain_type, arg);
                
                String sig = NamingCzar.jvmSignatureFor(prepended_domain, range_type, thisApi());

                emitInvokeGenericMethodClosure(sig, castToArrowType);

                
            } else if (obj instanceof AsIfExpr &&
                       assumedReceiverCall(x, (AsIfExpr) obj, domain_type, range_type)) {
                // the body that the assumed trait gives the method, called statically
            } else {
                if (assumptionCount(callArgList(arg)) > 0 && receiverType instanceof TraitType &&
                    methodIsOverloaded((TraitType) receiverType, method, Naming.NO_SELF))
                    throw sayWhat(x, ASSUMPTION_PARTIAL_CALL); // the receiver dispatches too
                // put object on stack
                obj.accept(this);
                if (receiverVariable == null) castReceiver(receiverCast, receiverType);
                // put args on stack
                if (receiverType instanceof TraitType &&
                    callTakesTupleBoxed((TraitType) receiverType, method, domain_type)) {
                    /* The method takes the tuple as one value (paramTypeAtInstance). */
                    pushTupleBoxed(arg, domain_type);
                    domain_type = NodeFactory.makeTupleType(NodeUtil.getSpan(domain_type), Useful.list(domain_type));
                } else
                    evalArg(x, domain_type, arg);
                if (receiverVariable == null)
                    methodCall(method, (TraitType)receiverType, domain_type, range_type);
                else
                    /* The class loader puts the static argument in the variable's place, and
                       turns the instruction where that is an object (MethodInstantiater). */
                    mv.visitMethodInsn(INVOKEINTERFACE,
                            NamingCzar.jvmTypeDesc(receiverVariable, thisApi(), Flatten.Role.CLASS),
                            method.getText(), NamingCzar.jvmSignatureFor(domain_type, range_type, thisApi()));
            }
        } finally {
            paramCount = savedParamCount;
        }

    }


    /**
     * The domain of a generic method's closure, the receiver first: the closure takes the
     * method's parameters as the method declares them (convertGenericMethodToClosureDecl).
     * Where the method has one parameter, its tuple is one value, the closure's second
     * parameter; where it has several, a tuple domain gives one parameter for each.
     *
     * @param receiverType
     * @param domain_type
     * @param one_parameter whether the method declares one parameter
     * @return
     */
    private Type receiverPrependedDomainType(Type receiverType, Type domain_type, boolean one_parameter) {
        Type prepended_domain = null;
        if (domain_type instanceof TupleType && !one_parameter) {
            TupleType tt = (TupleType) domain_type;
            prepended_domain = NodeFactory.makeTupleTypeOrType(tt, Useful.prepend(receiverType, tt.getElements()));
        } else {
            prepended_domain = NodeFactory.makeTupleType(domain_type.getInfo().getSpan(), Useful.list(receiverType, domain_type));
        }
        return prepended_domain;
    }

    /*
     * Whether the generic method that a dotted call names, with nsargs static arguments, at the
     * tuple domain_type, declares one parameter: a generic declaration of the name that the
     * receiver's type holds with nsargs static parameters declares one, and none declares a
     * parameter for each of the tuple's elements.  A declaration of another number of
     * parameters cannot take the call.
     */
    private boolean genericMethodTakesOneParameter(Type receiverType, IdOrOp method, int nsargs,
                                                   Type domain_type) {
        if (!(domain_type instanceof TupleType) || NodeUtil.isVoidType(domain_type)) return false;
        if (!(receiverType instanceof TraitType)) return false;
        int n = ((TupleType) domain_type).getElements().size();
        boolean one = false;
        for (scala.Tuple3<Functional, StaticTypeReplacer, TraitType> m :
                 methodsNamed((TraitType) receiverType, method, Naming.NO_SELF)) {
            Functional fnl = m._1();
            if (fnl.staticParameters().size() != nsargs) continue;
            int k = fnl.parameters().size();
            if (k == 1) one = true;
            else if (k == n) return false;
        }
        return one;
    }

    /*
     * Whether a dotted call of the method on a receiver of the type t, at the tuple domain_type,
     * passes its argument as one value: each declaration of the method that t holds and that
     * can take the tuple takes it so (paramTypeAtInstance), as a declaration over a type
     * parameter does where t makes it the tuple.  A declaration that takes the tuple's elements,
     * by one parameter of a tuple type or by one parameter for each, keeps them separate.
     */
    private boolean callTakesTupleBoxed(TraitType t, IdOrOp method, Type domain_type) {
        if (!(domain_type instanceof TupleType) || NodeUtil.isVoidType(domain_type)) return false;
        int n = ((TupleType) domain_type).getElements().size();
        /* The replacer of a declaration that t's own trait makes holds no static argument
         * of t; this one gives them. */
        StaticTypeReplacer own = null;
        Option<TypeConsIndex> oti = typeAnalyzer.traits().typeCons(t.getName());
        if (!t.getArgs().isEmpty() && oti.isSome() && oti.unwrap() instanceof TraitIndex &&
            ((TraitIndex) oti.unwrap()).staticParameters().size() == t.getArgs().size())
            own = new StaticTypeReplacer(((TraitIndex) oti.unwrap()).staticParameters(), t.getArgs());
        boolean boxed = false;
        for (scala.Tuple3<Functional, StaticTypeReplacer, TraitType> m :
                 methodsNamed(t, method, Naming.NO_SELF)) {
            Functional fnl = m._1();
            if (!fnl.staticParameters().isEmpty() || m._2() == null) continue;
            Type declared = NodeUtil.getParamType(fnl.parameters(), NodeUtil.getSpan(method));
            Type instance = m._2().replaceIn(declared);
            if (own != null) instance = own.replaceIn(instance);
            Type at = paramTypeAtInstance(declared, instance);
            if (takesTupleBoxed(at)) {
                if (((TupleType) ((TupleType) at).getElements().get(0)).getElements().size() == n)
                    boxed = true;
            } else if (at instanceof TupleType && ((TupleType) at).getElements().size() == n)
                return false;
        }
        return boxed;
    }

    /* The argument of a call, of the tuple type domain_type, as one value. */
    private void pushTupleBoxed(Expr arg, Type domain_type) {
        arg.accept(this);
        conditionallyCastParameter(arg, domain_type);
        paramCount = 1;
    }

    private Type sanitizePossibleStupidIntersectionType(Type receiverType) {
        if (receiverType instanceof TraitSelfType) {
            receiverType = ((TraitSelfType) receiverType).getNamed();
        }
        if (receiverType instanceof NamedType)
            return receiverType;
        if (receiverType instanceof IntersectionType) {
            IntersectionType it = (IntersectionType) receiverType;
            Type at = null;
            for (Type t : it.getElements()) {
                    t = sanitizePossibleStupidIntersectionType(t);
                    if (at == null)
                        at = t;
                    else {
                        CFormula c1 = typeAnalyzer.subtype(t, at);
                        CFormula c2 = typeAnalyzer.subtype(at, t);
                        if (Formula.isTrue(c1, typeAnalyzer)) {
                            at = t;
                        } else if (Formula.isTrue(c2, typeAnalyzer)) {
                            // at is subtype, do nothing.
                        } else {
                            return receiverType;
                        }
                       
                    }
                
            }
            // no method is called on a union: a conjunct above it has the method
            if (at instanceof com.sun.fortress.nodes.UnionType) return receiverType;
            return at;
        }
        return receiverType;
    }

    /*
     * The trait to which a dotted call casts a receiver whose static type is an
     * intersection that none of its conjuncts lies below, as a call typed by the
     * intersection of its candidates' return types is: the conjunct that declares or
     * inherits the called method, the most specific where several do.  The checker
     * finds the method among the methods of the conjuncts that are trait types; where
     * its arrow names the trait that declares the method, only the conjuncts that have
     * that declaration qualify, so that the JVM finds the method at the call's
     * signature; a getter's or setter's call carries the arrow too, which the checker
     * records on the field access.  Of several conjuncts
     * that neither lies below the other, each has that declaration and the object's
     * class runs its own: the first is taken.
     */
    private TraitType intersectionMethodOwner(ASTNode x, IntersectionType it, IdOrOp method,
                                              Option<Type> overloadingType) {
        List<TraitType> conjuncts = new ArrayList<TraitType>();
        traitConjuncts(it, conjuncts);
        TraitType owner = methodOwner(conjuncts, method, overloadingType);
        if (owner == null)
            throw sayWhat(x, "Can't find the owner of " + method.getText() + " among the conjuncts of " + it);
        return owner;
    }

    /* The one of the types conjuncts that intersectionMethodOwner takes; null where none has the method. */
    private TraitType methodOwner(List<TraitType> conjuncts, IdOrOp method, Option<Type> overloadingType) {
        Id declaring = null;
        if (overloadingType.isSome() && overloadingType.unwrap() instanceof ArrowType) {
            Option<MethodInfo> omi = ((ArrowType) overloadingType.unwrap()).getMethodInfo();
            if (omi.isSome()) {
                Type self = omi.unwrap().getSelfType();
                if (self instanceof TraitSelfType) self = ((TraitSelfType) self).getNamed();
                if (self instanceof TraitType) declaring = ((TraitType) self).getName();
            }
        }
        List<TraitType> owners = new ArrayList<TraitType>();
        for (TraitType c : conjuncts)
            for (scala.Tuple3<Functional, StaticTypeReplacer, TraitType> m : methodsNamed(c, method, Naming.NO_SELF))
                if (declaring != null && sameTraitName(m._3().getName(), declaring)) {
                    owners.add(c);
                    break;
                }
        if (owners.isEmpty()) return null;
        for (TraitType c : owners) {
            boolean below = true;
            for (TraitType d : owners)
                if (!typeAnalyzer.lteq(c, d)) { below = false; break; }
            if (below) return c;
        }
        return owners.get(0);
    }

    /*
     * The trait to which a dotted call casts a receiver whose static type is a type
     * variable: the variable's bound that declares or inherits the called method, the most
     * specific where several do, chosen as intersectionMethodOwner chooses among the
     * conjuncts of an intersection.  The bounds are those of the kind environment, a where
     * clause's among them; a bound that is not a trait type is not a candidate, as the
     * checker finds no method through one (Common.traitTypesCallable).  A bound that names a
     * where-clause variable, as X[\n\] in where [\nat n\]{U extends {X[\n\]}}, gives way to
     * its nearest supertypes that name none: a template is instantiated at the declaration's
     * own static parameters alone, so no class has the bound's name.  Where they lack the
     * method, the bound itself is the answer, whose name the caller must not write.
     */
    private TraitType typeVariableMethodOwner(ASTNode x, VarType v, IdOrOp method,
                                              Option<Type> overloadingType) {
        scala.Option<StaticParam> sp = typeAnalyzer.env().staticParam(v.getName());
        List<TraitType> bounds = new ArrayList<TraitType>();
        if (sp.isDefined())
            for (BaseType b : sp.get().getExtendsClause()) traitConjuncts(b, bounds);
        if (bounds.isEmpty())
            throw sayWhat(x, "Can't find a trait among the bounds of " + v + " that has " + method.getText());
        List<TraitType> named = new ArrayList<TraitType>();
        for (TraitType b : bounds)
            for (TraitType t : nearestSupertypesNot(b, u -> namesWhereVariable(u)))
                if (!named.contains(t)) named.add(t);
        TraitType owner = methodOwner(named, method, overloadingType);
        if (owner != null) return owner;
        return intersectionMethodOwner(x, NodeFactory.makeIntersectionType(NodeUtil.getSpan(v),
                                                                           new ArrayList<Type>(bounds)),
                                       method, overloadingType);
    }

    /* The trait types among the conjuncts of t, nested intersections opened, in their order. */
    private static void traitConjuncts(Type t, List<TraitType> into) {
        if (t instanceof TraitSelfType) t = ((TraitSelfType) t).getNamed();
        if (t instanceof IntersectionType)
            for (Type e : ((IntersectionType) t).getElements()) traitConjuncts(e, into);
        else if (t instanceof TraitType && !into.contains(t))
            into.add((TraitType) t);
    }

    /* Whether two trait names are one, the api compared where both name one. */
    private static boolean sameTraitName(Id a, Id b) {
        if (!a.getText().equals(b.getText())) return false;
        if (a.getApiName().isNone() || b.getApiName().isNone()) return true;
        return a.getApiName().unwrap().getText().equals(b.getApiName().unwrap().getText());
    }

    /* Casts the receiver on the stack to the class whose method the call names (methodCall):
       a payload object's class, where receiverType, the owner that intersectionMethodOwner
       found or the receiver's own type, is a payload object's; else that owner, if any. */
    private void castReceiver(TraitType owner, Type receiverType) {
        String payloadObject = NamingCzar.payloadObjectClass(receiverType, thisApi());
        if (payloadObject != null)
            mv.visitTypeInsn(CHECKCAST, payloadObject);
        else if (owner != null)
            InstantiatingClassloader.generalizedCastTo(mv, NamingCzar.jvmTypeDesc(owner, thisApi(), Flatten.Role.CAST_TARGET));
    }


    /**
     * @param prepended_domain
     * @param range_type
     * @param castToArrowType
     */
    private void emitInvokeGenericMethodClosure(String sig, String castToArrowType) {
        // System.err.println(desc+".apply"+sig+" call");
        mv.visitMethodInsn(INVOKEINTERFACE, castToArrowType,
                           Naming.APPLY_METHOD, sig);
    }

    /**
     * @param methodName
     * @param receiverType
     * @param prepended_domain
     * @param range_type
     * @param string_sargs
     * @param anySymbolic
     * @return
     */
    private String emitFindGenericMethodClosure(String methodName,
            Type receiverType, Type prepended_domain, Type range_type,
            String string_sargs, boolean anySymbolic) {
        
        if (receiverType instanceof TraitSelfType) {
            receiverType = ((TraitSelfType) receiverType).getNamed();
        }
        
        // Need to dup this so we will not re-eval.
        mv.visitInsn(DUP);
        
        if (anySymbolic) {
            String loadHash = Naming.opForString(Naming.hashMethod, string_sargs);
            mv.visitMethodInsn(INVOKESTATIC, Naming.magicInterpClass, loadHash, "()J");
            RTHelpers.symbolicLdc(mv, string_sargs);
        } else {
            // compute hashcode statically, push constant,
            long hash_sargs = MagicNumbers.hashStringLong(string_sargs);
            mv.visitLdcInsn(Long.valueOf(hash_sargs));
            // compute String, push constant
            mv.visitLdcInsn(string_sargs);
        }
        
        // invoke the oddly named method
        methodCall(methodName, (TraitType)receiverType, genericMethodClosureFinderSig);
        
        // cast the result
        // Cast-to-type is Arrow[\ receiverType; domain; range \]
        
        
        String castToArrowType = NamingCzar.makeArrowDescriptor(thisApi(), prepended_domain, range_type); 
        //mv.visitTypeInsn(CHECKCAST, castToArrowType);
        // got to do the more heavyweight thing, just in case.
        InstantiatingClassloader.generalizedCastTo(mv, castToArrowType);

        // swap w/ TOS
        mv.visitInsn(SWAP);
        return castToArrowType;
    }


    /**
     * @param expr
     * @return
     */
    private Type exprType(Expr expr) {
        Option<Type> exprType = expr.getInfo().getExprType();

        if (!exprType.isSome()) {
            throw sayWhat(expr, "Missing type information for " + expr);
        }

        Type ty = exprType.unwrap();
        if (ty instanceof TraitSelfType)
            ty = ((TraitSelfType)ty).getNamed();

        return ty;
    }
    private Option<Type> exprOptType(Expr expr) {
        Option<Type> exprType = expr.getInfo().getExprType();

        return exprType;
    }

    /*
     * The domain at which the function reference of the call being compiled is
     * called, where its declaration has a varargs parameter and the call goes to
     * the dispatch method at its number of arguments: set by evalVarargsArgs, read
     * once by forFunctionalRef.
     */
    private Type varargsDispatchDomain = null;

    /*
     * The arguments of a call whose declaration has a varargs parameter, the
     * domain vt: the plain arguments, then those that no plain parameter takes,
     * each at the varargs type, as the expansion rule reads the declaration at
     * the call's number of arguments (overloading.tex, section "Applicability for
     * Functionals with Varargs and Keyword Parameters").  The array is made where
     * the declaration is chosen: here, from the further arguments, in order
     * (functions.tex, section "Function Applications"); or, where the call's name
     * has a dispatch method at that number of arguments, in its branch for the
     * declaration (OverloadSet.armCallsVarargsDeclaration), which takes them
     * one by one.  arg is the call's argument, or null for an operator's operands.
     */
    private void evalVarargsArgs(ASTNode x, TupleType vt, Expr arg, List<Expr> exprs) {
        if (arg instanceof TupleExpr && ((TupleExpr) arg).getVarargs().isSome())
            throw sayWhat(arg, "Can't compile a spread argument to a varargs parameter yet");
        if (arg instanceof TupleExpr && !((TupleExpr) arg).getKeywords().isEmpty())
            throw sayWhat(arg, "Can't compile Keyword args yet");
        Type elem = vt.getVarargs().unwrap();
        /* One argument whose value is a tuple: its elements are the arguments, as the
         * checker reads a tuple against a varargs domain and walk passes them. */
        TupleType tupleArg = null;
        if (exprs.size() == 1 && !(arg instanceof TupleExpr)) {
            Type t = exprType(exprs.get(0));
            if (t instanceof TupleType && !NodeUtil.isVoidType(t))
                tupleArg = (TupleType) t;
        }
        int n = tupleArg == null ? exprs.size() : tupleArg.getElements().size();
        int p = vt.getElements().size();
        List<Type> ts = new ArrayList<Type>(vt.getElements());
        while (ts.size() < n) ts.add(elem);
        Span span = NodeUtil.getSpan(vt);
        Type expanded = n == 0 ? NodeFactory.makeVoidType(span)
            : n == 1 ? ts.get(0) : NodeFactory.makeTupleType(span, ts);
        if (tupleArg != null) {
            exprs.get(0).accept(this);
            String owner = NamingCzar.jvmTypeDesc(tupleArg, thisApi(), Flatten.Role.CLASS);
            for (int i = 0; i < n; i++) {
                String m = InstantiatingClassloader.TUPLE_TYPED_ELT_PFX + (i + Naming.TUPLE_ORIGIN);
                String sig = "()" + NamingCzar.jvmTypeDesc(tupleArg.getElements().get(i), thisApi(), Flatten.Role.RESULT);
                if (i < n - 1) mv.visitInsn(DUP);
                mv.visitMethodInsn(INVOKEINTERFACE, owner, m, sig);
                conditionallyCastParameter((Expr) null, ts.get(i));
                if (i < n - 1) mv.visitInsn(SWAP);
            }
        } else if (n > 1 && arg instanceof TupleExpr && pa.worthParallelizing((TupleExpr) arg)) {
            forExprsParallel(exprs, expanded, null);
        } else {
            for (int i = 0; i < n; i++) {
                exprs.get(i).accept(this);
                conditionallyCastParameter(exprs.get(i), ts.get(i));
            }
        }
        if (varargsCallDispatches(x, n)) {
            varargsDispatchDomain = expanded;
            if (arg != null) paramCount = n;
        } else {
            int[] slots = new int[n - p];
            String elemDesc = NamingCzar.jvmTypeDesc(elem, thisApi(), Flatten.Role.ELEMENT);
            for (int j = slots.length - 1; j >= 0; j--) {
                slots[j] = mv.createCompilerLocal("varargs$" + j, elemDesc);
                mv.visitVarInsn(ASTORE, slots[j]);
            }
            emitVarargsArray(mv, elem, slots, thisApi());
            for (int j = 0; j < slots.length; j++)
                mv.disposeCompilerLocal(slots[j]);
            if (arg != null) paramCount = p + 1;
        }
    }

    /*
     * Whether the call x of n arguments, of a function or operator whose chosen
     * declaration has a varargs parameter, goes to a dispatch method of n
     * parameters: one that the declaring component writes where another
     * declaration of the name takes n arguments (partitionByArgCount).  A call of
     * a closure or of a generic declaration calls the declaration itself.
     */
    private boolean varargsCallDispatches(ASTNode x, int n) {
        FunctionalRef fn = null;
        if (x instanceof _RewriteFnApp && ((_RewriteFnApp) x).getFunction() instanceof FunctionalRef)
            fn = (FunctionalRef) ((_RewriteFnApp) x).getFunction();
        else if (x instanceof OpExpr)
            fn = ((OpExpr) x).getOp();
        if (fn == null || fn.getNames().size() != 1 || !fn.getStaticArgs().isEmpty()) return false;
        if (fn instanceof FnRef && localFunctionOrNull((FnRef) fn) != null) return false;
        IdOrOp name = fn.getNames().get(0);
        IdOrOp local = NodeFactory.makeLocalIdOrOp(fn.getOriginalName());
        Option<APIName> oapi = name.getApiName();
        Set<? extends Functional> defs;
        if (oapi.isSome() && !oapi.unwrap().equals(thisApi())) {
            ApiIndex ai = env.api(oapi.unwrap());
            if (ai == null) return false;
            defs = ai.functions().matchFirst(local);
        } else {
            defs = ci.functions().matchFirst(local);
        }
        for (Functional d : defs)
            if (!d.staticParameters().isEmpty()) return false;
        return partitionByArgCount(defs).containsKey(n);
    }

    /*
     * The array of a varargs parameter, of the values in the JVM locals slots,
     * in order, made as walk makes it (NonPrimitive.buildEnvFromParams): the
     * library's factory __immutableFactory1[\T, 0, k\]() makes an
     * ImmutableArray1[\T, 0, k\], and init puts each value at its index, from 0.
     * The factory is a generic function, so its instance is a closure, which is
     * applied as a call of a generic function is (forFnRef, generateHigherOrderCall).
     * The template's name is that of the factory's declared header in the library,
     * __immutableFactory1[\T, nat b0, nat s0\]():ImmutableArray1[\T,b0,s0\].
     * The result, on the stack, is a value of the parameter's type,
     * ImmutableArray[\T, ZZ32\] (NamingCzar.varargsParamType).
     */
    public static void emitVarargsArray(MethodVisitor mv, Type elem, int[] slots, APIName api) {
        Span span = NodeUtil.getSpan(elem);
        TraitType varargsType = (TraitType) NamingCzar.varargsParamType(elem);
        APIName lib = varargsType.getName().getApiName().unwrap();
        Type zz32 = ((TypeArg) varargsType.getArgs().get(1)).getTypeArg();
        Id array1 = NodeFactory.makeId(span, lib, "ImmutableArray1");
        Type schemaRange = NodeFactory.makeTraitType(span, false, array1,
            Useful.<StaticArg>list(NodeFactory.makeTypeArg(NodeFactory.makeVarType(span, "T")),
                                   NodeFactory.makeIntArg(span, "b0"), NodeFactory.makeIntArg(span, "s0")),
            Collections.<StaticParam>emptyList());
        List<StaticArg> sargs = Useful.<StaticArg>list(NodeFactory.makeTypeArg(elem),
            NodeFactory.makeIntArgVal(span, "0"), NodeFactory.makeIntArgVal(span, String.valueOf(slots.length)));
        Type range = NodeFactory.makeTraitType(span, false, array1, sargs, Collections.<StaticParam>emptyList());
        ArrowType schema = NodeFactory.makeArrowType(span, NodeFactory.makeVoidType(span), schemaRange);
        ArrowType instance = NodeFactory.makeArrowType(span, NodeFactory.makeVoidType(span), range);
        Pair<String, String> pcm = NamingCzar.idToPackageClassAndName(
            NodeFactory.makeId(span, lib, WellKnownNames.varargsFactoryName), api);
        String PCN = Naming.genericFunctionPkgClass(pcm.first(), pcm.second(),
            NamingCzar.instantiatedGenericDecoration(sargs, api), NamingCzar.jvmTypeDesc(schema, api, Flatten.Role.CLASS));
        mv.visitFieldInsn(GETSTATIC, PCN, Naming.CLOSURE_FIELD_NAME, NamingCzar.jvmTypeDesc(instance, api, Flatten.Role.FIELD));
        mv.visitMethodInsn(INVOKEINTERFACE, NamingCzar.makeArrowDescriptor(instance, api),
                           Naming.APPLY_METHOD, NamingCzar.jvmSignatureFor(instance, api));
        String owner = NamingCzar.jvmTypeDesc(varargsType, api, Flatten.Role.CLASS);
        String initSig = NamingCzar.jvmSignatureFor(NodeFactory.makeTupleType(span, Useful.list(zz32, elem)),
                                                    NodeFactory.makeVoidType(span), api);
        String elemName = NamingCzar.jvmTypeDesc(elem, api, Flatten.Role.CAST_TARGET);
        for (int j = 0; j < slots.length; j++) {
            mv.visitInsn(DUP);
            mv.visitLdcInsn(Integer.valueOf(j));
            mv.visitMethodInsn(INVOKESTATIC, NamingCzar.internalFortressZZ32, NamingCzar.make,
                               Naming.makeMethodDesc(NamingCzar.descInt, NamingCzar.descFortressZZ32));
            mv.visitVarInsn(ALOAD, slots[j]);
            InstantiatingClassloader.generalizedCastTo(mv, elemName);
            mv.visitMethodInsn(INVOKEINTERFACE, owner, WellKnownNames.arrayPutter, initSig);
            mv.visitInsn(POP);
        }
    }

    /**
     * Puts the argument arg of the call x on the stack in the form that the callee's domain
     * domain_type gives it (NamingCzar.jvmSignatureFor): nothing at the domain (), the tuple's
     * elements at a tuple type, and one value at any other type, also a tuple or () at Any.
     */
    private void evalArg(ASTNode x, Type domain_type, Expr arg) {
        if (domain_type instanceof TupleType && ((TupleType) domain_type).getVarargs().isSome()) {
            evalVarargsArgs(x, (TupleType) domain_type, arg, callArgList(arg));
            return;
        }
        if (NodeUtil.isVoidType(domain_type)) {
            if (!(arg instanceof VoidLiteralExpr)) {
                arg.accept(this);
                mv.visitInsn(POP);
            }
            paramCount = 0;
        } else if (arg instanceof TupleExpr && NamingCzar.spreadsTuple(domain_type, Flatten.Role.PARAMETERS)) {
            TupleExpr targ = (TupleExpr) arg;
            TupleType arg_tt = (TupleType) domain_type;
            List<Type> arg_tts = arg_tt.getElements();
            List<Expr> exprs = targ.getExprs();
            int l = arg_tts.size();
            
            if (l > 1 && l == exprs.size() && pa.worthParallelizing(targ)) {
                // The arguments run as a tuple's elements do, each after
                // the first in a task, where the analyzer judges the
                // argument tuple worth it.
                forExprsParallel(exprs, arg_tt, null);
            } else {
                for (int i = 0; i < l; i++) {
                    Expr expr = exprs.get(i);
                    Type t = arg_tts.get(i);
                    receiveAt(expr, t);
                    expr.accept(this);

                    conditionallyCastParameter(expr, t);
                }
            }
            
            paramCount = l;
        } else {
            paramCount = 1; // for now; need to dissect tuple and do more.
            // Has to be the expr type so that we extract the pieces using the right methods.
            Type arg_t = arg.getInfo().getExprType().unwrap();
            if (NamingCzar.spreadsTuple(domain_type, Flatten.Role.PARAMETERS)) {
                // An argument of another type, as the union of two branches' tuple types, is
                // cast to the parameters' tuple type.
                boolean ofTupleType = NamingCzar.spreadsTuple(arg_t, Flatten.Role.PARAMETERS);
                TupleType arg_tt = (TupleType) (ofTupleType ? arg_t : domain_type);
                List<Type> arg_tts = arg_tt.getElements();
                // First eval the tuple-typed expr.
                // Then dup, extract one element, swap
                // Repeat till last element,
                // for it, do not dup or swap.
                arg.accept(this);
                if (!ofTupleType) conditionallyCastParameter(arg, arg_tt);
                int l = arg_tts.size();
                String owner = NamingCzar.jvmTypeDesc(arg_tt, thisApi(), Flatten.Role.CLASS);
                // each element goes to the parameter that takes it
                List<Type> takers = ((TupleType) domain_type).getElements();

                for (int i = 0; i < l; i++) {
                    Type t = arg_tts.get(i);
                    String m = InstantiatingClassloader.TUPLE_TYPED_ELT_PFX + (i + Naming.TUPLE_ORIGIN);
                    String sig = NamingCzar.jvmTypeDesc(t, thisApi(), Flatten.Role.RESULT);

                    if (i < l-1) {
                        mv.visitInsn(DUP);
                        mv.visitMethodInsn(INVOKEINTERFACE, owner, m, "()"+sig);
                        conditionallyCastParameter((Expr)null, t); // can't quite figure out what the type is here.
                        castTupleElement(t, takers.get(i));
                        mv.visitInsn(SWAP);
                    } else {
                        mv.visitMethodInsn(INVOKEINTERFACE, owner, m, "()"+sig);
                        conditionallyCastParameter((Expr)null, t); // can't quite figure out what the type is here.
                        castTupleElement(t, takers.get(i));
                    }
                }
               
            } else if (arg_t instanceof VarType ) { 
                arg.accept(this);
                conditionallyCastParameter(arg, arg_t);
            } else if (domain_type instanceof ArrowType) {
                receiveAt(arg, domain_type);
                arg.accept(this);
                conditionallyCastParameter(arg, domain_type);
            } else {
                arg.accept(this);
                castToTypeBelow(arg, domain_type);
            }
        }
    }


    /*
     * The checker reads self, in a trait whose comprises clause lists types
     * and in a trait with a self-type parameter, as also a value of those
     * types (traits.tex, section "Trait Declarations"), so self, or a value
     * that has its type, may stand where such a type is declared.  So may a
     * typecase clause's name at each of the types whose intersection it has
     * (typecase.tex, section "Typecase Expressions").  The JVM's verifier knows
     * only the one type at which the value is held, so the value on the stack is
     * cast to the declared type.
     */
    private void castToTypeBelow(Expr expr, Type declared) {
        // A declaration's self parameter, at a listed type's own declaration
        // that the call takes, is that type.
        if (declared instanceof TraitSelfType && ((TraitSelfType) declared).getComprised().isEmpty())
            declared = ((TraitSelfType) declared).getNamed();
        if (!(declared instanceof TraitType || declared instanceof VarType)) return;
        Option<Type> ot = expr.getInfo().getExprType();
        if (ot.isNone() || !heldAboveDeclared(ot.unwrap(), declared)) return;
        String cast_to = NamingCzar.jvmTypeDesc(declared, thisApi(), Flatten.Role.CAST_TARGET);
        InstantiatingClassloader.generalizedCastTo(mv, cast_to);
    }

    /*
     * Whether a value of the type t, which the checker found below declared, can be held at a
     * type that the JVM's verifier does not take at declared: self, where declared is a strict
     * subtype of self's trait; an intersection that holds self so, or of which no type lies
     * below the others, where declared is no interface, at which alone the verifier takes any
     * value; and a union, a typecase's, which has its arms' types, where one of them is so.
     * A trait that lists a type at a where-clause variable gets no cast: there the checker's
     * type names a variable of its own, which no class has.
     */
    private boolean heldAboveDeclared(Type t, Type declared) {
        if (t instanceof com.sun.fortress.nodes.UnionType) {
            for (Type e : ((com.sun.fortress.nodes.UnionType) t).getElements())
                if (heldAboveDeclared(e, declared)) return true;
            return false;
        }
        if (t instanceof IntersectionType) {
            for (Type e : ((IntersectionType) t).getElements())
                if (e instanceof TraitSelfType && heldAboveDeclared(e, declared)) return true;
            return sanitizePossibleStupidIntersectionType(t) instanceof IntersectionType &&
                !namesOpenedSize(declared) && !isInterface(declared);
        }
        if (!(t instanceof TraitSelfType)) return false;
        TraitSelfType self_t = (TraitSelfType) t;
        Type apparent = self_t.getNamed();
        if (self_t.getComprised().isEmpty() || !(apparent instanceof TraitType)) return false;
        if (typeAnalyzer.opensSizes(apparent)) return false;
        return !typeAnalyzer.lteq(apparent, declared) && typeAnalyzer.lteq(declared, apparent);
    }

    /* Whether t is a trait that the JVM knows as an interface, not as a class written by hand. */
    private boolean isInterface(Type t) {
        return t instanceof TraitType &&
            typeAnalyzer.typeCons(((TraitType) t).getName()).ast() instanceof TraitDecl &&
            !NamingCzar.typeIsFortressSpecialType(
                NamingCzar.jvmTypeDesc(t, thisApi(), Flatten.Role.CAST_TARGET));
    }

    private void conditionallyCastParameter(Expr expr, Type domain_type) {
        conditionallyCastParameter(expr == null ?
                Null.<Type>make() : expr.getInfo().getExprType(),
                domain_type);
    }
        /**
     * @param domain_type
     */
    private void conditionallyCastParameter(Option<Type> apparent_type, Type domain_type) {
        if (domain_type instanceof ArrowType) {
            // insert cast
            String cast_to = NamingCzar.jvmTypeDesc(domain_type, thisApi(), Flatten.Role.CAST_TARGET);
            InstantiatingClassloader.generalizedCastTo(mv, cast_to);
        } else if ((domain_type instanceof TupleType) && ((TupleType)domain_type).getElements().size() > 0) {
            // insert cast
            String cast_to = NamingCzar.jvmTypeDesc(domain_type, thisApi(), Flatten.Role.CAST_TARGET);
            InstantiatingClassloader.generalizedCastTo(mv, cast_to);
        } else if ((domain_type instanceof VarType) &&
                ((VarType)domain_type).getName().getText().equals(Naming.UP_INDEX)) {
            // insert cast
            String cast_to = NamingCzar.jvmTypeDesc(domain_type, thisApi(), Flatten.Role.CAST_TARGET);
            InstantiatingClassloader.generalizedCastTo(mv, cast_to);
        } else if (apparent_type.isNone() ||
                /* This will insert unnecessary casts, but the JIT should remove them
                 * It might be worthwhile to do a simple walk of supertraits of the
                 * apparent_type to see if the subtyping is a trivial instance of
                 * will-work-in-Java.
                 */
                0 != NodeComparator.compare(apparent_type.unwrap(), domain_type)) {
            String cast_to = NamingCzar.jvmTypeDesc(domain_type, thisApi(), Flatten.Role.CAST_TARGET);
            InstantiatingClassloader.generalizedCastTo(mv, cast_to);
        }
    }

    /* Casts an element of a tuple, on the stack at the type from, to the type of the name of a
       tuple binding or the parameter that takes it, where that is another arrow or tuple type:
       a function and a tuple implement the interface of their own type alone. */
    private void castTupleElement(Type from, Type to) {
        if ((to instanceof ArrowType || to instanceof TupleType) && 0 != NodeComparator.compare(from, to))
            conditionallyCastParameter(Wrapper.make(from), to);
    }

    private void generateHigherOrderCall(Type t) {
        if (!(t instanceof ArrowType)) {
            throw sayWhat(t,"Higher-order call to non-arrow type " + t);
        }
        ArrowType at = (ArrowType)t;
        String desc = NamingCzar.makeArrowDescriptor(at, thisApi());
        String sig = NamingCzar.jvmSignatureFor(at,thisApi());
        // System.err.println(desc+".apply"+sig+" call");
        mv.visitMethodInsn(INVOKEINTERFACE, desc,
                           Naming.APPLY_METHOD, sig);
    }

    /**
     * A numeral's place whose value is made once (P-176): the expression it computes, the
     * call of the numeral's coercion or a program's type's own minus on that call, and the
     * static field that holds the result and the method that fills it.  The component's
     * class makes it when it loads (owner null; its field is final, and the method fills the
     * field early), or, where the place's type names a type
     * variable, the class that holds the field makes it at the place's first evaluation in
     * each of its instances (genericNumeralPlace).
     */
    private static final class NumeralCoercionSite {
        final Expr whole;
        final _RewriteFnApp app;
        final String field;
        final String early;
        final String init;
        final String desc;
        final String owner;
        NumeralCoercionSite(Expr whole, _RewriteFnApp app, int k, String desc) {
            this.whole = whole; this.app = app; this.desc = desc;
            this.field = "numeral$coercion$" + k;
            this.early = "numeral$early$" + k;
            this.init = "numeral$init$" + k;
            this.owner = null;
        }
        NumeralCoercionSite(Expr whole, _RewriteFnApp app, String owner, String field, String init, String desc) {
            this.whole = whole; this.app = app; this.desc = desc;
            this.field = field;
            this.early = null;
            this.init = init;
            this.owner = owner;
        }
    }

    /**
     * The place already made for this node, or null: the code of a later arm of a group is
     * compiled twice, in its task class and in line (runArmInLine), and both copies read the
     * place that the first made, so that its numeral is one value (P-176).
     */
    private NumeralCoercionSite placeOf(Expr whole, _RewriteFnApp app) {
        for (NumeralCoercionSite site : numeralCoercionSites)
            if (site.app == app && site.whole == whole) return site;
        return null;
    }

    /** Reads a place's field, filling it first where it is not yet filled. */
    private void readPlace(NumeralCoercionSite site) {
        String owner = site.owner != null ? site.owner : packageAndClassName;
        org.objectweb.asm.Label have = new org.objectweb.asm.Label();
        mv.visitFieldInsn(GETSTATIC, owner, site.field, site.desc);
        mv.visitInsn(DUP);
        mv.visitJumpInsn(IFNONNULL, have);
        mv.visitInsn(POP);
        mv.visitMethodInsn(INVOKESTATIC, owner, site.init, "()" + site.desc);
        mv.visitLabel(have);
    }

    /** A numeral's place of this component, new or already made for this node, read here. */
    private void numeralSite(Expr whole, _RewriteFnApp app, String desc) {
        NumeralCoercionSite site = placeOf(whole, app);
        if (site == null) {
            int k = 0;
            for (NumeralCoercionSite s : numeralCoercionSites)
                if (s.owner == null) k++;
            site = new NumeralCoercionSite(whole, app, k, desc);
            numeralCoercionSites.add(site);
        }
        // The static initializer fills each place in turn; a place that code
        // run there reads before its turn is filled at that read.
        readPlace(site);
    }

    /** The coercion call that the static initializer is computing for its site, which it calls in place. */
    private _RewriteFnApp emittingNumeralSite = null;

    /**
     * The JVM descriptor of the result where x is a numeral's place: the call
     * of a coercion from the numeral's own type, NaturalNumeral or
     * RadixPointNumeral, into a type, the library's or a program's; null for
     * any other application, and where the type names a type variable, whose
     * value differs from instance to instance.
     */
    private String numeralCoercionSiteDesc(_RewriteFnApp x) {
        Expr fn = x.getFunction();
        Expr arg = x.getArgument();
        if (!(fn instanceof FnRef)) return null;
        FnRef ref = (FnRef) fn;
        if (localFunctionOrNull(ref) != null) return null;
        if (!(arg instanceof IntLiteralExpr || arg instanceof FloatLiteralExpr) || !numeralTyped(arg)) return null;
        if (!NamingCzar.isLiftedCoercionName(ref.getOriginalName().getText())) return null;
        Option<Type> ft = ref.getInfo().getExprType();
        if (ft.isNone() || !(ft.unwrap() instanceof ArrowType)) return null;
        Type range = ((ArrowType) ft.unwrap()).getRange();
        if (!(range instanceof TraitType) || mentionsTypeVariable(range)) return null;
        return NamingCzar.jvmTypeDesc(range, thisApi(), Flatten.Role.RESULT);
    }

    /** Whether x calls a coercion generic over a numeral's four numbers on a numeral. */
    private static boolean isNumeralCoercionCall(_RewriteFnApp x) {
        if (!(x.getFunction() instanceof FnRef)) return false;
        FnRef ref = (FnRef) x.getFunction();
        Expr arg = x.getArgument();
        if (!(arg instanceof IntLiteralExpr || arg instanceof FloatLiteralExpr) || !numeralTyped(arg)) return false;
        if (!NamingCzar.isLiftedCoercionName(ref.getOriginalName().getText())) return false;
        return ref.getStaticArgs().size() >= (arg instanceof FloatLiteralExpr ? 4 : 3);
    }

    /**
     * Whether x is a program's type's own prefix minus on the coercion of a
     * numeral, which the checker makes of a negative constant at that type
     * (P-174): one operand, a numeral's place, at the operand's own span.
     */
    private _RewriteFnApp negatedNumeralSite(OpExpr x) {
        if (x.getArgs().size() != 1 || !(x.getArgs().get(0) instanceof _RewriteFnApp)) return null;
        _RewriteFnApp app = (_RewriteFnApp) x.getArgs().get(0);
        if (!x.getOp().getOriginalName().getText().equals("-")) return null;
        if (!NodeUtil.getSpan(x).equals(NodeUtil.getSpan(app))) return null;
        if (numeralCoercionSiteDesc(app) == null) return null;
        Option<Type> t = x.getInfo().getExprType();
        if (t.isNone() || !(t.unwrap() instanceof TraitType) || mentionsTypeVariable(t.unwrap())) return null;
        return app;
    }

    /**
     * Whether x is a program's type's own prefix minus on the coercion of a numeral at a type
     * that names a type variable, as negatedNumeralSite is at a type that names none.
     */
    private _RewriteFnApp negatedGenericNumeral(OpExpr x) {
        if (x.getArgs().size() != 1 || !(x.getArgs().get(0) instanceof _RewriteFnApp)) return null;
        _RewriteFnApp app = (_RewriteFnApp) x.getArgs().get(0);
        if (!x.getOp().getOriginalName().getText().equals("-")) return null;
        if (!NodeUtil.getSpan(x).equals(NodeUtil.getSpan(app))) return null;
        if (!isNumeralCoercionCall(app)) return null;
        Option<Type> t = x.getInfo().getExprType();
        if (t.isNone() || !(t.unwrap() instanceof TraitType) || !mentionsTypeVariable(t.unwrap())) return null;
        return app;
    }

    /**
     * A numeral's place whose type names a type variable of its generic declaration: one value
     * for each instance (P-176), held in a static field of the class that the place's code is
     * in, which the class loader makes for each instance, and filled once, at the first
     * evaluation, by a synchronized method of that class.  A place already made for this node
     * is read where the first copy holds it (placeOf).  False, having emitted nothing, where
     * that class is an interface or the type is no trait's.
     */
    private boolean genericNumeralPlace(Expr whole, _RewriteFnApp app, Type type) {
        String owner = cw.className();
        type = withoutSelfType(type);
        if (owner == null || cw.isInterface() || !(type instanceof TraitType)) return false;
        NumeralCoercionSite made = placeOf(whole, app);
        if (made != null) {
            readPlace(made);
            return true;
        }
        String desc = NamingCzar.jvmTypeDesc(type, thisApi(), Flatten.Role.FIELD);
        int k = genericNumeralPlaces[0]++;
        String field = "numeral$place$" + k;
        String init = "numeral$place$init$" + k;
        cw.visitField(ACC_PUBLIC + ACC_STATIC, field, desc, null, null);
        CodeGenMethodVisitor savedMv = mv;
        _RewriteFnApp savedSite = emittingNumeralSite;
        try {
            mv = cw.visitCGMethod(ACC_PUBLIC + ACC_STATIC + ACC_SYNCHRONIZED, init, "()" + desc, null, null);
            mv.visitCode();
            org.objectweb.asm.Label done = new org.objectweb.asm.Label();
            mv.visitFieldInsn(GETSTATIC, owner, field, desc);
            mv.visitJumpInsn(IFNONNULL, done);
            emittingNumeralSite = app;
            if (whole == app) emitNumeralCoercionCall(app);
            else whole.accept(this);
            mv.visitFieldInsn(PUTSTATIC, owner, field, desc);
            mv.visitLabel(done);
            mv.visitFieldInsn(GETSTATIC, owner, field, desc);
            methodReturnAndFinish();
        } finally {
            mv = savedMv;
            emittingNumeralSite = savedSite;
        }
        NumeralCoercionSite site = new NumeralCoercionSite(whole, app, owner, field, init, desc);
        numeralCoercionSites.add(site);
        readPlace(site);
        return true;
    }

    /**
     * Each numeral's place is one value (P-176), made once: the component's
     * class computes it in its static initializer, when it loads, and keeps it
     * in a static final field that each evaluation of the place reads, written
     * here alone: the JVM refuses a write of a final static field outside the
     * static initializer from class-file version 53. A coercion that raises
     * fails the load of the component's class.
     */
    private void emitNumeralCoercionSites() {
        for (NumeralCoercionSite site : numeralCoercionSites) {
            if (site.owner != null) continue;
            mv.visitMethodInsn(INVOKESTATIC, packageAndClassName, site.init, "()" + site.desc);
            mv.visitFieldInsn(PUTSTATIC, packageAndClassName, site.field, site.desc);
        }
    }

    /**
     * The place's static final field, and the method that makes its value once
     * and answers it, called by the static initializer and by a read before the
     * initializer's turn (readPlace); the value waits in a private field until
     * the initializer writes the final one.
     */
    private void emitNumeralSiteInitializer(NumeralCoercionSite site) {
        CodeGenMethodVisitor savedMv = mv;
        try {
            cw.visitField(ACC_PUBLIC + ACC_STATIC + ACC_FINAL, site.field, site.desc, null, null);
            cw.visitField(ACC_PRIVATE + ACC_STATIC, site.early, site.desc, null, null);
            mv = cw.visitCGMethod(ACC_PUBLIC + ACC_STATIC, site.init, "()" + site.desc, null, null);
            mv.visitCode();
            org.objectweb.asm.Label done = new org.objectweb.asm.Label();
            mv.visitFieldInsn(GETSTATIC, packageAndClassName, site.early, site.desc);
            mv.visitJumpInsn(IFNONNULL, done);
            _RewriteFnApp saved = emittingNumeralSite;
            emittingNumeralSite = site.app;
            try {
                if (site.whole == site.app) emitNumeralCoercionCall(site.app);
                else site.whole.accept(this);
            } finally {
                emittingNumeralSite = saved;
            }
            mv.visitFieldInsn(PUTSTATIC, packageAndClassName, site.early, site.desc);
            mv.visitLabel(done);
            mv.visitFieldInsn(GETSTATIC, packageAndClassName, site.early, site.desc);
            methodReturnAndFinish();
        } finally {
            mv = savedMv;
        }
    }

    /** Whether the numeral node is typed by its own numeral type, NaturalNumeral or RadixPointNumeral. */
    private static boolean numeralTyped(Expr x) {
        Option<Type> t = x.getInfo().getExprType();
        return t.isSome() && com.sun.fortress.compiler.Types.isNumeralType(t.unwrap());
    }

    /** Whether the type names a type variable other than the given static parameters. */
    private static boolean mentionsTypeVariableOtherThan(Type t, List<StaticParam> params) {
        final Set<String> named = new HashSet<String>();
        for (StaticParam sp : params) named.add(sp.getName().getText());
        final boolean[] found = { false };
        t.accept(new com.sun.fortress.nodes.NodeDepthFirstVisitor_void() {
            @Override public void forVarType(VarType v) {
                if (!named.contains(v.getName().getText())) found[0] = true;
            }
        });
        return found[0];
    }

    /** Whether the type names a type variable anywhere. */
    private static boolean mentionsTypeVariable(Type t) {
        final boolean[] found = { false };
        t.accept(new com.sun.fortress.nodes.NodeDepthFirstVisitor_void() {
            @Override public void forVarType(VarType v) { found[0] = true; }
        });
        return found[0];
    }

    /** The name of the method of a numeral coercion over a natural numeral's or a radix-point numeral's numbers. */
    static String numeralMethodName(String coercion, boolean radixPoint) {
        return coercion + (radixPoint ? "№point" : "№natural");
    }

    /** The type of the four numbers as values: ZZ, exact integers (P-174, P-40). */
    private static Type numeralNumberType() {
        return com.sun.fortress.scala_src.typechecker.staticenv.KindEnv$.MODULE$.exactValueType();
    }

    private static Type withoutSelfType(Type t) {
        return t instanceof TraitSelfType ? ((TraitSelfType) t).getNamed() : t;
    }

    /**
     * The bounded number types into which a numeral coercion's number
     * converts: the method of FZZ that converts it, and the JVM type of the
     * type's payload.
     */
    private static final Map<String, String[]> NUMBER_CONVERSIONS = new HashMap<String, String[]>();
    static {
        NUMBER_CONVERSIONS.put("ZZ32", new String[] { "numberAsZZ32", NamingCzar.descInt });
        NUMBER_CONVERSIONS.put("ZZ64", new String[] { "numberAsZZ64", NamingCzar.descLong });
        NUMBER_CONVERSIONS.put("NN32", new String[] { "numberAsNN32", NamingCzar.descInt });
        NUMBER_CONVERSIONS.put("NN64", new String[] { "numberAsNN64", NamingCzar.descLong });
        NUMBER_CONVERSIONS.put("ZZ8", new String[] { "numberAsZZ8", NamingCzar.descInt });
        NUMBER_CONVERSIONS.put("ZZ16", new String[] { "numberAsZZ16", NamingCzar.descInt });
        NUMBER_CONVERSIONS.put("NN8", new String[] { "numberAsNN8", NamingCzar.descInt });
        NUMBER_CONVERSIONS.put("NN16", new String[] { "numberAsNN16", NamingCzar.descInt });
        NUMBER_CONVERSIONS.put("RR64", new String[] { "numberAsRR64", NamingCzar.descDouble });
        NUMBER_CONVERSIONS.put("RR32", new String[] { "numberAsRR32", NamingCzar.descFloat });
    }

    /**
     * In the method of a numeral coercion's numbers (numeralCoercionMethods),
     * a number that the checker converts where it stands: the reference to the
     * ZZ parameter that holds it, typed at a bounded number type of the
     * library, converted into that type from the ZZ on the stack (literals.tex,
     * "Literals").
     */
    private void convertNumber(VarRef v, VarCodeGen vcg) {
        if (!(vcg.fortressType instanceof TraitType) || !((TraitType) vcg.fortressType).getName().getText().equals("ZZ"))
            return;
        Option<Type> et = v.getInfo().getExprType();
        if (et.isNone()) return;
        Type t = withoutSelfType(et.unwrap());
        if (!(t instanceof TraitType) || NamingCzar.payloadObjectClass(t, thisApi()) == null) return;
        String[] conversion = NUMBER_CONVERSIONS.get(((TraitType) t).getName().getText());
        if (conversion == null) return;
        String payload = conversion[1];
        String method = conversion[0];
        String desc = NamingCzar.jvmTypeDesc(t, thisApi(), Flatten.Role.RESULT);
        mv.visitTypeInsn(CHECKCAST, "com/sun/fortress/compiler/runtimeValues/FZZ");
        mv.visitMethodInsn(INVOKEVIRTUAL, "com/sun/fortress/compiler/runtimeValues/FZZ", method, "()" + payload);
        mv.visitMethodInsn(INVOKESTATIC, desc.substring(1, desc.length() - 1), NamingCzar.make,
                           Naming.makeMethodDesc(payload, desc));
    }

    /**
     * The numeral coercions of this component, each as one function whose
     * value parameters are the numeral's numbers as ZZ values, n, r and v, or
     * n, m, r and v, and whose static parameters are only those of the
     * coercion's type: the coercion of Gen[\T\] stays generic in T alone, so
     * the class loader makes a class for each type argument and none for a
     * numeral. Each place calls it once, from this component or another.
     */
    private List<FnDecl> numeralCoercionMethods(Component x) {
        List<FnDecl> out = new ArrayList<FnDecl>();
        for (Decl d : x.getDecls()) {
            if (!(d instanceof FnDecl)) continue;
            FnDecl f = (FnDecl) d;
            FnHeader h = f.getHeader();
            String name = NodeUtil.nameString(NodeUtil.getName(f));
            if (!NamingCzar.isLiftedCoercionName(name) || f.getBody().isNone()) continue;
            List<Param> ps = h.getParams();
            if (ps.size() != 1 || ps.get(0).getIdType().isNone() || h.getReturnType().isNone()) continue;
            Type pt = (Type) ps.get(0).getIdType().unwrap();
            if (!com.sun.fortress.compiler.Types.isNumeralType(pt)) continue;
            boolean point = com.sun.fortress.compiler.Types.isRadixPointNumeralType(pt);
            int k = point ? 4 : 3;
            List<StaticParam> sps = h.getStaticParams();
            if (sps.size() < k) continue;
            List<StaticParam> kept = new ArrayList<StaticParam>(sps.subList(0, sps.size() - k));
            List<Param> numbers = new ArrayList<Param>();
            for (StaticParam sp : sps.subList(sps.size() - k, sps.size())) {
                Id n = NodeFactory.makeId(NodeUtil.getSpan(sp), sp.getName().getText());
                numbers.add(NodeFactory.makeParam(NodeUtil.getSpan(sp), Modifiers.None, n, numeralNumberType()));
            }
            Span span = NodeUtil.getSpan(f);
            Id mname = NodeFactory.makeId(span, numeralMethodName(name, point));
            out.add(NodeFactory.makeFnDecl(span, Modifiers.None, mname, kept, numbers,
                                           Option.<Type>some(withoutSelfType(h.getReturnType().unwrap())),
                                           Option.<List<Type>>none(), Option.<com.sun.fortress.nodes.WhereClause>none(),
                                           Option.<com.sun.fortress.nodes.Contract>none(), f.getBody()));
        }
        return out;
    }

    /**
     * The call of a numeral's coercion, as the call of its method of the four
     * numbers (numeralCoercionMethods) on the numeral's numbers as ZZ
     * constants, with the coercion type's own static arguments; the call of a
     * coercion that is not generic over the numbers stays as it is.
     */
    private void emitNumeralCoercionCall(_RewriteFnApp app) {
        if (!isNumeralCoercionCall(app)) {
            emitFnApp(app);
            return;
        }
        FnRef ref = (FnRef) app.getFunction();
        boolean point = app.getArgument() instanceof FloatLiteralExpr;
        int k = point ? 4 : 3;
        Span span = NodeUtil.getSpan(app);
        List<StaticArg> sas = ref.getStaticArgs();
        List<StaticArg> kept = new ArrayList<StaticArg>(sas.subList(0, sas.size() - k));
        Type zz = numeralNumberType();
        List<Expr> lits = new ArrayList<Expr>();
        List<Type> domain = new ArrayList<Type>();
        for (StaticArg a : sas.subList(sas.size() - k, sas.size())) {
            if (!(a instanceof IntArg) || !(((IntArg) a).getIntVal() instanceof IntBase))
                throw sayWhat(app, "A numeral coercion's static argument is not a number: " + a);
            BigInteger b = ((IntBase) ((IntArg) a).getIntVal()).getIntVal().getIntVal();
            lits.add(ExprFactory.makeIntLiteralExpr(NodeFactory.makeExprInfo(span, false, Option.<Type>some(zz)), b));
            domain.add(zz);
        }
        TupleType dt = NodeFactory.makeTupleType(span, domain);
        TupleExpr tuple = ExprFactory.makeTupleExpr(span, false, Option.<Type>some(dt), lits);
        Type range = withoutSelfType(((ArrowType) ref.getInfo().getExprType().unwrap()).getRange());
        ArrowType arrow = NodeFactory.makeArrowType(span, dt, range);
        IdOrOp n0 = ref.getNames().size() == 1 ? ref.getNames().get(0) : ref.getOriginalName();
        String mname = numeralMethodName(ref.getOriginalName().getText(), point);
        Id local = NodeFactory.makeId(span, mname);
        Id named = n0.getApiName().isSome() ? NodeFactory.makeId(n0.getApiName().unwrap(), local) : local;
        Option<Type> schema = Option.<Type>none();
        if (!kept.isEmpty()) {
            Type sr = ref.getOverloadingSchema().isSome() && ref.getOverloadingSchema().unwrap() instanceof ArrowType
                ? withoutSelfType(((ArrowType) ref.getOverloadingSchema().unwrap()).getRange()) : range;
            schema = Option.<Type>some(NodeFactory.makeArrowType(span, dt, sr));
        }
        FnRef m = ExprFactory.makeFnRef(span, false, Option.<Type>some(arrow), kept,
                                        ExprFactory.defaultLexicalDepth, local,
                                        Collections.<IdOrOp>singletonList(named),
                                        Collections.<com.sun.fortress.nodes.Overloading>emptyList(),
                                        Collections.<com.sun.fortress.nodes.Overloading>emptyList(),
                                        Option.<Type>some(arrow), schema);
        emitFnApp(ExprFactory.make_RewriteFnApp(span, m, tuple));
    }

    /**
     * The constant of a numeral's place where the fold of its coercion
     * (NumeralCoercionFold) ends in a JVM int, long, float or double: that
     * value, boxed as the place's type is.
     */
    private boolean emitFoldedNumeral(_RewriteFnApp x, String desc) {
        Object k = NumeralCoercionFold.fold((FnRef) x.getFunction(), x.getArgument(), component.getName().getText(), facts);
        if (k == null) return false;
        String prim = k instanceof Integer ? NamingCzar.descInt : k instanceof Long ? NamingCzar.descLong
                    : k instanceof Float ? NamingCzar.descFloat : NamingCzar.descDouble;
        if (!desc.startsWith("L") || !desc.endsWith(";")) return false;
        addLineNumberInfo(x);
        if (k instanceof Integer) pushInteger(((Integer) k).intValue());
        else mv.visitLdcInsn(k);
        mv.visitMethodInsn(INVOKESTATIC, desc.substring(1, desc.length() - 1), NamingCzar.make,
                           Naming.makeMethodDesc(prim, desc));
        return true;
    }

    public void for_RewriteFnApp(_RewriteFnApp x) {
        debug("for_RewriteFnApp ", x,
                     " args = ", x.getArgument(), " function = ", x.getFunction(),
              " function class = ", x.getFunction());
        if (x == emittingNumeralSite) {
            emitNumeralCoercionCall(x);
            return;
        }
        String siteDesc = numeralCoercionSiteDesc(x);
        if (siteDesc != null) {
            if (emitFoldedNumeral(x, siteDesc)) return;
            numeralSite(x, x, siteDesc);
            return;
        }
        if (isNumeralCoercionCall(x)) {
            // A place whose value depends on a type variable: one value for each instance.
            if (genericNumeralPlace(x, x, ((ArrowType) ((FnRef) x.getFunction()).getInfo().getExprType().unwrap()).getRange()))
                return;
            emitNumeralCoercionCall(x);
            return;
        }
        emitFnApp(x);
    }

    /*
     * A call of a generic function whose static arguments hold a size that the checker opened:
     * the fresh name n#k that it gives the size of a value of a trait whose comprises clause
     * lists a type at a where-clause size, as reflect(x) passed where N[\n\] is expected
     * (Specification/basic/trait-parameters.tex, section "Nat and Int Parameters").  No class
     * can be named at such a size, so the callee is instantiated when the call runs, as a
     * dispatch method's generic arm instantiates its declaration (OverloadSet,
     * RTHelpers.loadClosureClass), with each static argument's descriptor (P-41): an opened
     * size's read off the argument whose parameter type is a trait at it, and each other's
     * pushed as rttiOfStaticArg pushes it.  The arguments are evaluated, and the answer is
     * cast, at their types with a type that names an opened size written at its nearest
     * supertype that names none (supertypeNamingNoOpenedSize).  False, having emitted
     * nothing, where no static argument is an opened size, or where the call has a form
     * that this does not take: an opened size inside a type argument, an opened size that no
     * argument's type carries as a static argument, a static argument that is a bool, an
     * opr or a size expression, or a varargs parameter.
     */
    private boolean openedSizeCall(_RewriteFnApp x, FnRef fn, Expr arg) {
        List<StaticArg> sargs = fn.getStaticArgs();
        if (sargs.isEmpty() || localFunctionOrNull(fn) != null) return false;
        boolean anyOpened = false;
        for (StaticArg sa : sargs) {
            if (sa instanceof IntArg && Formula.isOpenedSize(((IntArg) sa).getIntVal())) anyOpened = true;
            else if (namesOpenedSize(sa)) return false;
        }
        if (!anyOpened || fn.getOverloadingSchema().isNone()) return false;
        ArrowType arrow = (ArrowType) fn.getInfo().getExprType().unwrap();
        Type domain_type = arrow.getDomain();
        if (domain_type instanceof TupleType && ((TupleType) domain_type).getVarargs().isSome()) return false;
        List<Type> dts = (domain_type instanceof TupleType) ? ((TupleType) domain_type).getElements()
                                                             : Useful.list(domain_type);
        int m = dts.size();
        if (m < 1) return false;
        /* The argument that carries each opened size, and the place of the size among the static
           arguments of its type. */
        int[] carrier = new int[sargs.size()];
        int[] place = new int[sargs.size()];
        for (int k = 0; k < sargs.size(); k++) {
            carrier[k] = -1;
            StaticArg sa = sargs.get(k);
            if (sa instanceof IntArg && Formula.isOpenedSize(((IntArg) sa).getIntVal())) {
                String opened = ((IntRef) ((IntArg) sa).getIntVal()).getName().getText();
                for (int j = 0; j < m && carrier[k] < 0; j++) {
                    if (!(dts.get(j) instanceof TraitType)) continue;
                    TraitType t = (TraitType) dts.get(j);
                    if (!sizesAndTypesOnly(t)) continue;
                    List<StaticArg> targs = t.getArgs();
                    for (int p = 0; p < targs.size(); p++)
                        if (targs.get(p) instanceof IntArg &&
                            ((IntArg) targs.get(p)).getIntVal() instanceof IntRef &&
                            ((IntRef) ((IntArg) targs.get(p)).getIntVal()).getName().getText().equals(opened)) {
                            carrier[k] = j;
                            place[k] = p;
                            break;
                        }
                }
                if (carrier[k] < 0) return false;
            } else if (!(sa instanceof TypeArg) &&
                       !(sa instanceof IntArg && (((IntArg) sa).getIntVal() instanceof IntBase ||
                                                  ((IntArg) sa).getIntVal() instanceof IntRef))) {
                return false;
            } else if (sa instanceof TypeArg && !rttiOfStaticArg(null, sa)) {
                return false;
            }
        }

        /* The arguments, each at its type with an opened size's at a supertype naming none. */
        List<Type> evalTypes = new ArrayList<Type>();
        for (Type t : dts) {
            Type u = supertypeNamingNoOpenedSize(t);
            evalTypes.add(u == null ? (Type) NodeFactory.makeAnyType(NodeUtil.getSpan(t)) : u);
        }
        Type evalDomain = (domain_type instanceof TupleType)
            ? NodeFactory.makeTupleType(NodeUtil.getSpan(domain_type), evalTypes) : evalTypes.get(0);
        fnRefIsApply = false;
        evalArg(x, evalDomain, arg);
        int[] slots = new int[m];
        for (int j = m - 1; j >= 0; j--) {
            slots[j] = mv.createCompilerLocal("openedSizeArg$" + j, "Ljava/lang/Object;");
            mv.visitVarInsn(ASTORE, slots[j]);
        }

        /* The callee's template, as a call that writes its static arguments names it
           (forFunctionalRef), instantiated at the static arguments' descriptors, through
           the call's own table of instances (openedSizeTable). */
        openedSizeTable();
        Pair<String, String> calleeInfo = functionalRefToPackageClassAndMethod(fn);
        mv.visitLdcInsn(genericTemplate(fn, calleeInfo.first(), calleeInfo.second(),
                Naming.LEFT_OXFORD + Naming.RIGHT_OXFORD, null, arrow).first());
        /* Six descriptors at most as arguments of their own, more in an array, as
           RTHelpers.loadClosureClass takes them. */
        boolean inArray = sargs.size() > 6;
        if (inArray) {
            mv.visitLdcInsn(sargs.size());
            mv.visitTypeInsn(ANEWARRAY, Naming.RTTI_CONTAINER_TYPE);
        }
        for (int k = 0; k < sargs.size(); k++) {
            if (inArray) {
                mv.visitInsn(DUP);
                mv.visitLdcInsn(k);
            }
            if (carrier[k] >= 0) {
                TraitType t = (TraitType) dts.get(carrier[k]);
                String stem = stemFromId(t.getName(), packageAndClassName);
                String rttiInterface = Naming.stemInterfaceToRTTIinterface(stem);
                mv.visitVarInsn(ALOAD, slots[carrier[k]]);
                mv.visitTypeInsn(CHECKCAST, Naming.ANY_TYPE_CLASS);
                mv.visitMethodInsn(INVOKEINTERFACE, Naming.ANY_TYPE_CLASS, Naming.RTTI_GETTER,
                        Naming.STATIC_PARAMETER_GETTER_SIG);
                mv.visitTypeInsn(CHECKCAST, rttiInterface);
                mv.visitMethodInsn(INVOKEINTERFACE, rttiInterface,
                        Naming.staticParameterGetterName(stem, Naming.STATIC_PARAMETER_ORIGIN + place[k]),
                        Naming.STATIC_PARAMETER_GETTER_SIG);
            } else {
                rttiOfStaticArg(mv, sargs.get(k));
            }
            if (inArray) mv.visitInsn(AASTORE);
        }
        mv.visitMethodInsn(INVOKESTATIC, Naming.RT_HELPERS, "loadClosureClass", inArray
                ? Naming.makeMethodDesc(Naming.CACHE_TABLE_DESC + NamingCzar.descString +
                                        Naming.RTTI_CONTAINER_ARRAY_DESC,
                                        Naming.internalToDesc(NamingCzar.internalObject))
                : InstantiatingClassloader.jvmSignatureForOnePlusNTypes(
                        Naming.CACHE_TABLE_TYPE + ";L" + NamingCzar.internalString, sargs.size(),
                        Naming.RTTI_CONTAINER_TYPE, Naming.internalToDesc(NamingCzar.internalObject)));
        InstantiatingClassloader.generalizedCastTo(mv, NamingCzar.objectAbstractArrowTypeForNParams(m));
        for (int j = 0; j < m; j++) {
            mv.visitVarInsn(ALOAD, slots[j]);
            mv.disposeCompilerLocal(slots[j]);
        }
        mv.visitMethodInsn(INVOKEINTERFACE, NamingCzar.objectArrowTypeForNParams(m), Naming.APPLY_METHOD,
                InstantiatingClassloader.jvmSignatureForNTypes(m, NamingCzar.internalObject,
                        Naming.internalToDesc(NamingCzar.internalObject)));
        Type answer = supertypeNamingNoOpenedSize(arrow.getRange());
        if (answer != null)
            InstantiatingClassloader.generalizedCastTo(mv, NamingCzar.jvmTypeDesc(answer, thisApi(), Flatten.Role.CAST_TARGET));
        return true;
    }

    /*
     * Pushes the table of the callee's instances for a call at an opened size: a static field
     * of the class that holds the call, made at the call's first run (as genericNumeralPlace
     * makes its value), so that the class loader is asked only for an instance that the table
     * lacks, as a dispatch method's generic arm keeps its instances in the component's table
     * (OverloadSet) and a generic method's finder in its own (generateGenericMethodClosureFinder).
     * The key, a sum of the static arguments' serial numbers, each times a constant of its
     * position (RTHelpers.loadClosureClass), finds a chain of the callee's instances, each
     * kept with the serial numbers that it was made for, which a hit compares.  In an
     * interface, which holds no such method, a fresh table each time.
     */
    private void openedSizeTable() {
        String owner = cw.className();
        if (owner == null || cw.isInterface()) {
            mv.visitTypeInsn(NEW, Naming.CACHE_TABLE_TYPE);
            mv.visitInsn(DUP);
            mv.visitMethodInsn(INVOKESPECIAL, Naming.CACHE_TABLE_TYPE, "<init>", "()V");
            return;
        }
        int k = openedSizeTables[0]++;
        String field = "openedSize$table$" + k;
        String init = "openedSize$table$init$" + k;
        String desc = Naming.CACHE_TABLE_DESC;
        cw.visitField(ACC_PUBLIC + ACC_STATIC, field, desc, null, null);
        CodeGenMethodVisitor savedMv = mv;
        try {
            mv = cw.visitCGMethod(ACC_PUBLIC + ACC_STATIC + ACC_SYNCHRONIZED, init, "()" + desc, null, null);
            mv.visitCode();
            org.objectweb.asm.Label done = new org.objectweb.asm.Label();
            mv.visitFieldInsn(GETSTATIC, owner, field, desc);
            mv.visitJumpInsn(IFNONNULL, done);
            mv.visitTypeInsn(NEW, Naming.CACHE_TABLE_TYPE);
            mv.visitInsn(DUP);
            mv.visitMethodInsn(INVOKESPECIAL, Naming.CACHE_TABLE_TYPE, "<init>", "()V");
            mv.visitFieldInsn(PUTSTATIC, owner, field, desc);
            mv.visitLabel(done);
            mv.visitFieldInsn(GETSTATIC, owner, field, desc);
            methodReturnAndFinish();
        } finally {
            mv = savedMv;
        }
        org.objectweb.asm.Label have = new org.objectweb.asm.Label();
        mv.visitFieldInsn(GETSTATIC, owner, field, desc);
        mv.visitInsn(DUP);
        mv.visitJumpInsn(IFNONNULL, have);
        mv.visitInsn(POP);
        mv.visitMethodInsn(INVOKESTATIC, owner, init, "()" + desc);
        mv.visitLabel(have);
    }

    /* Whether the static arguments of the type t are types and sizes only, so that its
       descriptor's getters follow its static parameters. */
    private boolean sizesAndTypesOnly(TraitType t) {
        for (StaticArg a : t.getArgs())
            if (!(a instanceof TypeArg || a instanceof IntArg)) return false;
        return true;
    }

    /* Whether the node n names a size that the checker opened (Formula.isOpenedSize). */
    private static boolean namesOpenedSize(Node n) {
        final boolean[] found = { false };
        n.accept(new com.sun.fortress.nodes.NodeDepthFirstVisitor_void() {
            @Override public void forIntRef(IntRef r) {
                if (Formula.isOpenedSize(r)) found[0] = true;
            }
        });
        return found[0];
    }

    /*
     * Pushes, where m is not null, the descriptor of the static argument sa, a type or a size
     * that is no opened size, as the class loader makes one for a static argument of a class
     * that it instantiates (MethodInstantiater.rttiReference): where sa names a static
     * parameter of the code that holds the call, a type variable or a size, through the class
     * loader, which writes the instance's (MethodInstantiater.RTTI_METHOD); else a literal
     * size's from RTTIsize.of, a trait type's without static arguments from its descriptor
     * class, and a trait type's at types and literal sizes from its descriptor class's
     * factory.  Answers whether sa has such a form; with m null it pushes nothing.
     */
    private boolean rttiOfStaticArg(MethodVisitor m, StaticArg sa) {
        if (sa instanceof IntArg && ((IntArg) sa).getIntVal() instanceof IntRef ||
            sa instanceof TypeArg && namesStaticParameterOfContext(((TypeArg) sa).getTypeArg())) {
            if (m != null)
                m.visitMethodInsn(INVOKESTATIC, Naming.magicInterpClass,
                        Naming.opForString(MethodInstantiater.RTTI_METHOD,
                                NamingCzar.instantiatedGenericDecoration(Useful.list(sa), thisApi())),
                        "()" + Naming.RTTI_CONTAINER_DESC);
            return true;
        }
        if (sa instanceof IntArg && ((IntArg) sa).getIntVal() instanceof IntBase) {
            if (m != null) {
                String d = NamingCzar.instantiatedGenericDecoration(Useful.list(sa), thisApi());
                MethodInstantiater.sizeReference(m, d.substring(1, d.length() - 1));
            }
            return true;
        }
        if (!(sa instanceof TypeArg) || !(((TypeArg) sa).getTypeArg() instanceof TraitType)) return false;
        TraitType t = (TraitType) ((TypeArg) sa).getTypeArg();
        if (t.getArgs().isEmpty()) {
            if (m != null)
                m.visitFieldInsn(GETSTATIC, NamingCzar.jvmTypeDesc(t, thisApi(), Flatten.Role.CLASS) + Naming.RTTI_CLASS_SUFFIX,
                        Naming.RTTI_SINGLETON, Naming.RTTI_CONTAINER_DESC);
            return true;
        }
        for (StaticArg a : t.getArgs())
            if (!(a instanceof TypeArg || a instanceof IntArg && ((IntArg) a).getIntVal() instanceof IntBase) ||
                !rttiOfStaticArg(null, a))
                return false;
        if (m != null) {
            for (StaticArg a : t.getArgs())
                rttiOfStaticArg(m, a);
            m.visitMethodInsn(INVOKESTATIC, Naming.stemClassToRTTIclass(stemFromId(t.getName(), packageAndClassName)),
                    Naming.RTTI_FACTORY, Naming.rttiFactorySig(t.getArgs().size()));
        }
        return true;
    }

    /* Whether the type t names a type variable or a size, which only a static parameter of
       the code that holds it can be. */
    private static boolean namesStaticParameterOfContext(Type t) {
        final boolean[] found = { false };
        t.accept(new com.sun.fortress.nodes.NodeDepthFirstVisitor_void() {
            @Override public void forVarType(VarType v) { found[0] = true; }
            @Override public void forIntRef(IntRef r) { found[0] = true; }
            @Override public void forBoolRef(com.sun.fortress.nodes.BoolRef r) { found[0] = true; }
        });
        return found[0];
    }

    /* Whether the type t names a where-clause variable of the declarations around, which no
       template of the compiled code has a place for. */
    private boolean namesWhereVariable(Type t) {
        final boolean[] found = { false };
        t.accept(new com.sun.fortress.nodes.NodeDepthFirstVisitor_void() {
            private void see(Id name) { if (typeAnalyzer.env().isWhereVariable(name)) found[0] = true; }
            @Override public void forVarType(VarType v) { see(v.getName()); }
            @Override public void forIntRef(IntRef r) { see(r.getName()); }
            @Override public void forBoolRef(com.sun.fortress.nodes.BoolRef r) { see(r.getName()); }
        });
        return found[0];
    }

    /*
     * The type t where it names no opened size; else, of its nearest supertypes that name
     * none, the ones that no other lies below, and of those the one with the most static
     * arguments, which keeps the most of t, the first found among equals: so
     * Array1[\E,0,n#1\] is written as Array[\E,ZZ32\], not as Rank1.  Null where none is found.
     */
    private Type supertypeNamingNoOpenedSize(Type t) {
        if (!namesOpenedSize(t)) return t;
        List<TraitType> found = nearestSupertypesNot(t, u -> namesOpenedSize(u));
        TraitType best = null;
        for (TraitType c : found) {
            boolean minimal = true;
            for (TraitType o : found)
                if (o != c && below(o, c)) { minimal = false; break; }
            if (minimal && (best == null || c.getArgs().size() > best.getArgs().size()))
                best = c;
        }
        return best;
    }

    /*
     * The type t where classless does not hold of it; else its nearest supertypes of which it
     * does not hold, found breadth-first along the extends clauses, the static arguments put
     * in, without going above one.  classless holds of a trait type that no class has, since
     * it names an opened size or a where-clause variable.
     */
    private List<TraitType> nearestSupertypesNot(Type t, java.util.function.Predicate<TraitType> classless) {
        List<TraitType> found = new ArrayList<TraitType>();
        java.util.LinkedList<Type> queue = new java.util.LinkedList<Type>();
        queue.add(t);
        int steps = 0;
        while (!queue.isEmpty() && steps++ < 256) {
            Type u = queue.removeFirst();
            if (!(u instanceof TraitType)) continue;
            TraitType tt = (TraitType) u;
            if (!classless.test(tt)) {
                if (!found.contains(tt)) found.add(tt);
                continue;
            }
            Option<TypeConsIndex> oti = typeAnalyzer.traits().typeCons(tt.getName());
            if (oti.isNone() || !(oti.unwrap() instanceof TraitIndex)) continue;
            TraitIndex ti = (TraitIndex) oti.unwrap();
            if (ti.staticParameters().size() != tt.getArgs().size()) continue;
            StaticTypeReplacer r = new StaticTypeReplacer(ti.staticParameters(), tt.getArgs());
            for (TraitTypeWhere ttw : ti.extendsTypes())
                queue.add(r.replaceIn(ttw.getBaseType()));
        }
        return found;
    }

    /* Whether s is a strict subtype of t, false where the type analyzer cannot tell. */
    private boolean below(Type s, Type t) {
        try {
            return typeAnalyzer.lteq(s, t) && !typeAnalyzer.lteq(t, s);
        } catch (RuntimeException e) {
            return false;
        }
    }

    private void emitFnApp(_RewriteFnApp x) {
        // This is a little weird.  If a function takes no arguments the parser gives me a void literal expr
        // however I don't want to be putting a void literal on the stack because it gets in the way.
        int savedParamCount = paramCount;
        boolean savedFnRefIsApply = fnRefIsApply;
        try {
            Expr arg = x.getArgument();
            Expr fn = x.getFunction();
            
            // need to use closure if fn is generic and instantiating with a
            // tuple type for the entire parameter list.
            boolean useClosure =
                !(fn instanceof FunctionalRef) 
                || ((FunctionalRef) fn).getStaticArgs().size() > 0
                || (fn instanceof FnRef && localFunctionOrNull((FnRef) fn) != null)
                ;

            if (useClosure && fn instanceof FnRef && openedSizeCall(x, (FnRef) fn, arg))
                return;
            if (useClosure) {
                if (fn instanceof FunctionalRef && ((FunctionalRef) fn).getStaticArgs().size() > 0 &&
                    assumptionCount(callArgList(arg)) > 0)
                    refuseGenericAssumption((FunctionalRef) fn);
                // Higher-order call.
                fn.accept(this); // Puts the VarRef function on the stack.
                /* A variable that holds an overloaded function, at the arrow type of the
                   declaration that the call chooses: its closure is the overloaded function's
                   at another arrow type (forFnRef), which the cast wraps. */
                VarCodeGen held = fn instanceof VarRef ?
                    getLocalVarOrNull(((VarRef) fn).getVarId(), ((VarRef) fn).getStaticArgs()) : null;
                if (held != null && held.fortressType instanceof IntersectionType)
                    conditionallyCastParameter((Expr) null, exprType(fn));
            }
            fnRefIsApply = false;
            Type domain_type = ((ArrowType)(x.getFunction().getInfo().getExprType().unwrap())).getDomain();
            evalArg(x, domain_type, arg);
            fnRefIsApply = true;
            if (useClosure) {
                generateHigherOrderCall(exprType(fn));
            } else {
                callArgsForAssumption = callArgList(arg);
                try {
                    x.getFunction().accept(this);
                } finally {
                    callArgsForAssumption = null;
                }
            }
        } finally {
            paramCount = savedParamCount;
            fnRefIsApply = savedFnRefIsApply;
        }
    }

    public void for_RewriteFnOverloadDecl(_RewriteFnOverloadDecl x) {
        IdOrOp name = x.getName();
        com.sun.fortress.nodes.Type ty = x.getType().unwrap();
        RewrittenSet named = rewrittenSet(x);

        /* The name lists the declarations, so two such nodes of one name, made for calls at
           two arrows, write the same set: the first writes it. */
        String nm = name.stringName();
        boolean setWritten = !rewrittenOverloadsWritten.add(nm);

        for (Map.Entry<Integer, Set<OverloadSet.TaggedFunctionName>> entry :
                 named.members.entrySet()) {
            Set<OverloadSet.TaggedFunctionName> fs = entry.getValue();
            if (fs.size() > 1) {
                OverloadSet os = named.sets.get(entry.getKey());
                if (!setWritten) {
                    os.generateAnOverloadDefinition(nm, cw);
                    rewrittenOverloadsWritten.addAll(os.getOverloadSubsets().keySet());
                }
                if (ty instanceof ArrowType)
                    forwardToPrincipal(nm, (ArrowType) ty, os);
            } else if (named.members.size() > 1 && !setWritten) {
                forwardToMember(nm, fs.iterator().next());
            }
        }

    }

    /*
     * An overload set that the overload rewrite declares (_RewriteFnOverloadDecl): its
     * members, by their number of parameters; for each number that two or more members take,
     * the OverloadSet, split, so that its principal member is found, the declaration than
     * which each other is more specific, at whose signature the set's method is written.
     */
    private static final class RewrittenSet {
        final MultiMap<Integer, OverloadSet.TaggedFunctionName> members =
            new MultiMap<Integer, OverloadSet.TaggedFunctionName>();
        final Map<Integer, OverloadSet.AmongApis> sets = new HashMap<Integer, OverloadSet.AmongApis>();

        /* The one member of n parameters; null where there are more or none. */
        OverloadSet.TaggedFunctionName alone(int n) {
            Set<OverloadSet.TaggedFunctionName> ms = members.get(n);
            return ms == null || ms.size() != 1 ? null : ms.iterator().next();
        }
    }

    /* This component's RewrittenSets, by name, which forComponent builds before the code that
       names them, at the component's type analyzer; one map for the component and each nested
       scope's CodeGen. */
    private final Map<String, RewrittenSet> rewrittenSets;

    /*
     * The set that x declares, built once for each name, for its declaration
     * (for_RewriteFnOverloadDecl) and for the references that name it (genericTemplate): the
     * name lists the members, so every declaration of one name has the same set.  The
     * overload rewriter wrote each member's api.
     */
    private RewrittenSet rewrittenSet(_RewriteFnOverloadDecl x) {
        RewrittenSet named = rewrittenSets.get(x.getName().getText());
        if (named != null) return named;
        if (refusals.isUnprepared(x)) throw sayWhat(x, "an overload set that is refused");
        named = new RewrittenSet();
        for (IdOrOp fn : x.getFns()) {
            Option<APIName> fnapi = fn.getApiName();
            APIName apiname = fnapi.unwrap(thisApi());
            Set<Function> set_of_f = fnapi.isNone() ? ci.functions().matchFirst(fn)
                : env.api(apiname).functions().matchFirst(NodeFactory.makeLocalIdOrOp(fn));
            for (Function f : set_of_f)
                named.members.putItem(f.parameters().size(), new OverloadSet.TaggedFunctionName(apiname, f));
        }
        for (Map.Entry<Integer, Set<OverloadSet.TaggedFunctionName>> entry : named.members.entrySet()) {
            if (entry.getValue().size() < 2) continue;
            OverloadSet.AmongApis os = new OverloadSet.AmongApis(thisApi(), x.getName(),
                                                       typeAnalyzer, entry.getValue(), entry.getKey());
            os.setCallTargets(new OverloadSet.CallTargets() {
                public Functional above(APIName api, Functional f) {
                    return api.equals(thisApi()) ? null : apiDeclarationAbove(api, f);
                }
                public boolean callsGenericAbove(MethodVisitor m, OverloadSet.TaggedFunctionName f, String sig) {
                    GenericCover g = f.getA().equals(thisApi()) ? null : genericCoverAbove(f.getA(), f.getF());
                    if (g != null) callGenericCover(m, g, sig, f.getReturnType(), f.getA());
                    return g != null;
                }
            });
            os.split(true);
            named.sets.put(entry.getKey(), os);
        }
        rewrittenSets.put(x.getName().getText(), named);
        return named;
    }

    /*
     * Where the members of a caller's overload set differ in their number of parameters, a
     * number that one member alone has gets no overload method from the split, and a call
     * that chose that member names the method at its signature: the method nm there calls the
     * member's plain method, or the api's uncovered declaration above a covered one
     * (apiDeclarationAbove, genericCoverAbove), as a direct call does.  A generic member needs none: the call
     * names its own template (genericTemplate).
     */
    private void forwardToMember(String nm, OverloadSet.TaggedFunctionName f) {
        if (!f.getF().staticParameters().isEmpty()) return;
        String sig = NamingCzar.jvmSignatureFor(f.getF(), f.getA());
        List<String> args = NamingCzar.parseArgs(Naming.mangleMethodSignature(sig));
        for (String a : args)
            if (a.charAt(0) != 'L') return;
        if (!rewrittenOverloadsWritten.add(nm + sig)) return;
        Functional w = f.getA().equals(thisApi()) ? null : apiDeclarationAbove(f.getA(), f.getF());
        String targetSig = w == null ? sig : NamingCzar.jvmSignatureFor(w, f.getA());
        MethodVisitor fmv = cw.visitMethod(ACC_PUBLIC + ACC_STATIC, nm, sig, null, null);
        fmv.visitCode();
        for (int k = 0; k < args.size(); k++)
            fmv.visitVarInsn(ALOAD, k);
        GenericCover g = f.getA().equals(thisApi()) || w != null ? null : genericCoverAbove(f.getA(), f.getF());
        if (g != null) {
            callGenericCover(fmv, g, sig, f.getReturnType(), f.getA());
        } else {
            fmv.visitMethodInsn(INVOKESTATIC, NamingCzar.apiAndMethodToMethodOwner(f.getA(), f.getF()),
                    NamingCzar.apiAndMethodToMethod(f.getA(), f.getF()), targetSig);
            if (!sig.substring(sig.indexOf(')')).equals(targetSig.substring(targetSig.indexOf(')'))))
                InstantiatingClassloader.generalizedCastTo(fmv,
                        NamingCzar.jvmTypeDesc(f.getF().getReturnType().unwrap(), f.getA(), Flatten.Role.CAST_TARGET));
        }
        fmv.visitInsn(ARETURN);
        fmv.visitMaxs(Naming.ignoredMaxsParameter, Naming.ignoredMaxsParameter);
        fmv.visitEnd();
    }

    /* The names of the overload methods that for_RewriteFnOverloadDecl has written, each
       also with its signature. */
    private final Set<String> rewrittenOverloadsWritten = new HashSet<String>();

    /*
     * The overload method nm at the signature of the call's arrow ty, where that is not the
     * principal member's: it passes its arguments to the method at the principal member's
     * signature.  The call names the method at the arrow of the declaration that the checker
     * chose, and where a trait's functional method and that of an object that the trait's
     * comprises clause lists tie, the checker chooses either, so the call can name it at the
     * object's narrower parameter types.  No method is written where the set has no principal
     * member, or a generic one, or where the two signatures differ in their number of
     * parameters.
     */
    private void forwardToPrincipal(String nm, ArrowType ty, OverloadSet os) {
        String principalSig = os.getSignature();
        if (!os.getOverloadSubsets().containsKey(nm + principalSig)) return;
        String callSig = NamingCzar.jvmTypeDesc(ty, component.getName(), Flatten.Role.METHOD);
        if (callSig.equals(principalSig) || rewrittenOverloadsWritten.contains(nm + callSig)) return;
        /* Each argument is a reference, as every Fortress value is. */
        List<String> callArgs = NamingCzar.parseArgs(Naming.mangleMethodSignature(callSig));
        if (callArgs.size() != NamingCzar.parseArgs(Naming.mangleMethodSignature(principalSig)).size())
            return;
        for (String a : callArgs)
            if (a.charAt(0) != 'L') return;
        rewrittenOverloadsWritten.add(nm + callSig);
        MethodVisitor fmv = cw.visitMethod(ACC_PUBLIC + ACC_STATIC, nm, callSig, null, null);
        fmv.visitCode();
        for (int k = 0; k < callArgs.size(); k++)
            fmv.visitVarInsn(ALOAD, k);
        fmv.visitMethodInsn(INVOKESTATIC, packageAndClassName, nm, principalSig);
        if (!callSig.substring(callSig.indexOf(')')).equals(principalSig.substring(principalSig.indexOf(')'))))
            InstantiatingClassloader.generalizedCastTo(fmv, NamingCzar.jvmTypeDesc(ty.getRange(), thisApi(), Flatten.Role.CAST_TARGET));
        fmv.visitInsn(ARETURN);
        fmv.visitMaxs(Naming.ignoredMaxsParameter, Naming.ignoredMaxsParameter);
        fmv.visitEnd();
    }

    static String implMethodName(Functional f) {
        String s = f.name().getText();
        if (f instanceof FunctionalMethod) {
            return Naming.fmDottedName(s, ((FunctionalMethod)f).selfPosition());
        } else {
            return s;
        }
    }
    
    /**
     * Creates overloaded functions for any overloads present at the top level
     * of this component.  Top level overloads are those that might be exported;
     * Reference overloads are rewritten into _RewriteFnOverloadDecl nodes
     * and generated in the normal visits.
     */
    public static NamingCzar.OverloadNames generateTopLevelOverloads(APIName api_name,
            Map<IdOrOpOrAnonymousName,MultiMap<Integer, Functional>> size_partitioned_overloads,
            TypeAnalyzer ta,
            CodeGenClassWriter cw,
            CodeGen cg,
            OverloadSet.Factory overload_factory
            ) {

        /* The scope's names, which each of its overload sets takes as it splits. */
        NamingCzar.OverloadNames overloaded_names_and_sigs = new NamingCzar.OverloadNames();

        for (Map.Entry<IdOrOpOrAnonymousName, MultiMap<Integer, Functional>> entry1 :
                 size_partitioned_overloads.entrySet()) {
            IdOrOpOrAnonymousName  name = entry1.getKey();
            MultiMap<Integer, Functional> partitionedByArgCount = entry1.getValue();

            for (Map.Entry<Integer, Set<Functional>> entry :
                partitionedByArgCount.entrySet()) {
                int i = entry.getKey();
                Set<Functional> fs = entry.getValue();
                Functional one_f = fs.iterator().next();

                try {
                    OverloadSet os = overload_factory.make(api_name, name,
                                ta, fs, i);
                    os.takeNamesIn(overloaded_names_and_sigs);

                    /*
                     * Temporarily, do not generate code for generic
                     * overloads.  Many of them are statically resolved,
                     * and this includes the cases necessary for reduction.
                     */
                    os.split(true);

                    String s = name.stringName();
                    String s2 = NamingCzar.apiAndMethodToMethod(api_name, s);

                    os.generateAnOverloadDefinition(s2, cw);
                } catch (RuntimeException | Error ex) {
                    if (cg == null) throw ex;
                    cg.refusals.add(fs, ex);
                }
                if (cg != null) {
                    /* Need to check if the overloaded function happens to match
                     * a name in an API that this component exports; if so,
                     * generate a forwarding wrapper from the
                     * 
                     * ????
                     */
                }

           }
        }
        // StringBuilder sb = new StringBuilder("api ");
        // sb.append(api_name);
        // sb.append(" has overloads:\n");
        // for (String s : overloaded_names_and_sigs) {
        //     sb.append("  ");
        //     sb.append(s);
        //     sb.append("\n");
        // }
        // System.err.println(sb.toString());
        return overloaded_names_and_sigs;
    }

    public static Map<IdOrOpOrAnonymousName, MultiMap<Integer, Functional>>
       sizePartitionedOverloads(Relation<IdOrOpOrAnonymousName, ? extends Functional> fns) {

        Map<IdOrOpOrAnonymousName, MultiMap<Integer, Functional>> result =
            new BATree<IdOrOpOrAnonymousName,
            MultiMap<Integer, Functional>>(NodeComparator.IoooanComparer);
            // new HashMap<IdOrOpOrAnonymousName, MultiMap<Integer, Functional>>();

        for (IdOrOpOrAnonymousName name : fns.firstSet()) {
            Set<? extends Functional> defs = fns.matchFirst(name);
            if (defs.size() <= 1) continue;

            MultiMap<Integer, Functional> partitionedByArgCount = partitionByArgCount(defs);
            if (partitionedByArgCount.size() > 0)
                result.put(name, partitionedByArgCount);
        }

        return result;
    }


    /**
     * @param defs
     * @return
     */
    public static MultiMap<Integer,  Functional> partitionByArgCount(
            Set<? extends Functional> defs) {
        MultiMap<Integer, Functional> partitionedByArgCount =
            new MultiMap<Integer, Functional>(DefaultComparator.<Integer>normal());

        /* A declaration with a varargs parameter is a member at each number of
         * arguments from its plain parameters' to the most that another member
         * takes, read there by the expansion rule (overloading.tex, section
         * "Applicability for Functionals with Varargs and Keyword Parameters").
         * Beyond, it is alone, and a call makes its array (evalVarargsArgs). */
        int most = -1;
        for (Functional d : defs)
            most = Math.max(most, d.parameters().size() - (OverloadSet.VarargsExpansion.expands(d) ? 1 : 0));
        for (Functional d : defs) {
            if (OverloadSet.VarargsExpansion.expands(d)) {
                for (int k = d.parameters().size() - 1; k <= most; k++)
                    partitionedByArgCount.putItem(k, new OverloadSet.VarargsExpansion((DeclaredFunction) d, k));
            } else
                partitionedByArgCount.putItem(d.parameters().size(), d);
        }

        for (Integer k : new ArrayList<Integer>(partitionedByArgCount.keySet())) {
            Set<Functional> sf = partitionedByArgCount.get(k);
            if (sf != null && sf.size() <= 1)
                partitionedByArgCount.remove(k);
        }
        return partitionedByArgCount;
    }

    public static MultiMap<Integer,  Functional> partitionByMethodArgCount(
            OverloadingOracle oa, 
            Set<? extends Functional> defs) {
        MultiMap<Integer, Functional> partitionedByArgCount =
            new MultiMap<Integer, Functional>(DefaultComparator.<Integer>normal());

        for (Functional d : defs) {
            partitionedByArgCount.putItem(d.parameters().size(), d);
        }

        for (Functional d : defs) {
            Set<Functional> sf = partitionedByArgCount.get(d.parameters().size());
            if (sf != null && sf.size() <= 1)
                partitionedByArgCount.remove(d.parameters().size());
        }
        return partitionedByArgCount;
    }

    private List<Decl> topSortDeclsByDependencies(List<Decl> decls) {
        HashMap<IdOrOp, TopSortItemImpl<Decl>> varToNode =
            new HashMap<IdOrOp, TopSortItemImpl<Decl>>(2 * decls.size());
        List<TopSortItemImpl<Decl>> nodes = new ArrayList(decls.size());
        for (Decl d : decls) {
            TopSortItemImpl<Decl> node =
                new TopSortItemImpl<Decl>(d);
            nodes.add(node);
            if (d instanceof VarDecl) {
                VarDecl vd = (VarDecl)d;
                for (LValue lv : vd.getLhs()) {
                    varToNode.put(lv.getName(), node);
                }
            } else if (d instanceof TraitObjectDecl) {
                TraitObjectDecl tod = (TraitObjectDecl)d;
                IdOrOpOrAnonymousName name = tod.getHeader().getName();
                if (name instanceof IdOrOp) {
                    varToNode.put((IdOrOp)name, node);
                }
            } else {
                throw sayWhat(d, " can't sort non-value-creating decl by dependencies.");
            }
        }
        for (TopSortItemImpl<Decl> node : nodes) {
            for (IdOrOp freeVar : fv.freeVars(node.x)) {
                TopSortItemImpl<Decl> dest = varToNode.get(freeVar);
                if (dest != null && dest != node) {
                    dest.edgeTo(node);
                }
            }
        }
        // TODO: can't handle cycles!
        nodes = TopSort.depthFirst(nodes);
        List<Decl> result = new ArrayList(nodes.size());
        for (TopSortItemImpl<Decl> node : nodes) {
            result.add(node.x);
        }
        return result;
    }

    /**
     * Traits compile to interfaces.  These are all the abstract methods that
     * the interface will require.
     *
     * @param decls
     */
    private void dumpTraitMethodSigs(List<Decl> decls) {
        debug("dumpSigs", decls);
        for (Decl d : decls) {
            debug("dumpSigs decl =", d);
            if (!(d instanceof FnDecl))
                throw sayWhat(d);

            FnDecl f = (FnDecl) d;
            FnHeader h = f.getHeader();
            List<StaticParam> sparams = h.getStaticParams();

            List<Param> params = h.getParams();
            int selfIndex = NodeUtil.selfParameterIndex(params);
            boolean  functionalMethod = selfIndex != Naming.NO_SELF;

            if (sparams.size() > 0) {
                // Not handling overload-based name-forwarding of generic methods yet.
                List<StaticParam> tsp = currentTraitObjectDecl.getHeader().getStaticParams();

                String method_name = NamingCzar.genericMethodName(new FnNameInfo(f, tsp, thisApi()), selfIndex, thisApi());
                CodeGenMethodVisitor mv = cw.visitCGMethod(ACC_ABSTRACT + ACC_PUBLIC, method_name, genericMethodClosureFinderSig, null, null);
                mv.visitMaxs(Naming.ignoredMaxsParameter, Naming.ignoredMaxsParameter);
                mv.visitEnd();
            } else {
                IdOrOpOrAnonymousName xname = h.getName();
                IdOrOp name = (IdOrOp) xname;

                String desc = NamingCzar.jvmSignatureFor(f,component.getName());
                if (functionalMethod) {
                    desc = Naming.removeNthSigParameter(desc, selfIndex);
                }

                // TODO what about overloading collisions in an interface?
                // it seems wrong to publicly mangle.
                String mname = functionalMethod ? Naming.fmDottedName(
                        singleName(name), selfIndex) : singleName(name); 
                abstractMethod(desc, mname);
                // provide both overloaded and single names in abstract decl.
                abstractMethod(desc, NamingCzar.ownName(mname, true));
            }
        }
    }


    /**
     * @param desc
     * @param mname
     */
    public void abstractMethod(String desc, String mname) {
        CodeGenMethodVisitor mv = cw.visitCGMethod(ACC_ABSTRACT + ACC_PUBLIC,
                        mname, desc, null, null);

        mv.visitMaxs(Naming.ignoredMaxsParameter, Naming.ignoredMaxsParameter);
        mv.visitEnd();
    }
    
    public static Naming.XlationData xlationData(String tag) {
        return
            new Naming.XlationData(tag);
    }

    /**
     * @param id
     * @param PCN
     * @return
     */
    public static String stemFromId(Id id, String PCN) {
        return NamingCzar.jvmClassForToplevelTypeDecl(id,"",PCN);
    }


    public void setCw(CodeGenClassWriter cw) {
        this.cw = cw;
    }


    public CodeGenClassWriter getCw() {
        return cw;
    }   
    
}
