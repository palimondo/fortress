package com.sun.fortress.compiler.disambiguator;

import com.sun.fortress.compiler.index.GrammarIndex;
import com.sun.fortress.compiler.index.TypeAliasIndex;
import com.sun.fortress.compiler.index.TypeConsIndex;
import com.sun.fortress.nodes.Id;
import com.sun.fortress.nodes.IdOrOp;
import com.sun.fortress.nodes.StaticParam;
import com.sun.fortress.nodes.TypeAlias;
import com.sun.fortress.nodes_util.NodeFactory;
import com.sun.fortress.nodes_util.NodeUtil;
import edu.rice.cs.plt.tuple.Option;

import java.util.Collections;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;

/**
 * The type aliases that a declaration's where clause declares, each a type
 * constructor of its name in the declaration (declarations.tex, "type aliases
 * in where clauses"; trait-parameters.tex, "Where Clauses"), as a top-level
 * alias is one in its unit.  An unqualified name of one of them names it,
 * whatever the enclosing scopes declare under that name.
 */
public class LocalTypeAliasEnv extends DelegatingTypeNameEnv {
    private final Map<String, TypeAliasIndex> _aliases = new HashMap<String, TypeAliasIndex>();

    public LocalTypeAliasEnv(TypeNameEnv parent, List<TypeAlias> aliases) {
        super(parent);
        for (TypeAlias a : aliases) _aliases.put(a.getName().getText(), new TypeAliasIndex(a));
    }

    private boolean declares(IdOrOp name) {
        return name instanceof Id && ((Id) name).getApiName().isNone() && _aliases.containsKey(name.getText());
    }

    @Override
    public Option<StaticParam> hasTypeParam(IdOrOp name) {
        return declares(name) ? Option.<StaticParam>none() : super.hasTypeParam(name);
    }

    @Override
    public Set<Id> explicitTypeConsNames(Id name) {
        return declares(name) ? Collections.singleton(NodeFactory.makeId(NodeUtil.getSpan(name), name.getText()))
                              : super.explicitTypeConsNames(name);
    }

    @Override
    public TypeConsIndex typeConsIndex(Id name) {
        return declares(name) ? _aliases.get(name.getText()) : super.typeConsIndex(name);
    }

    @Override
    public Set<Id> explicitGrammarNames(String name) {
        return Collections.emptySet();
    }

    @Override
    public boolean hasGrammar(String name) {
        return false;
    }

    @Override
    public boolean hasQualifiedGrammar(Id name) {
        return false;
    }

    @Override
    public Set<Id> onDemandGrammarNames(String name) {
        return Collections.emptySet();
    }

    @Override
    public Option<GrammarIndex> grammarIndex(Id name) {
        return Option.none();
    }

    @Override
    public String toString() {
        return _aliases.keySet() + "  " + super.toString();
    }
}
