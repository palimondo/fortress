package com.sun.fortress.compiler.phases;

import com.sun.fortress.compiler.AnalyzeResult;
import com.sun.fortress.compiler.FactsPublisher;
import com.sun.fortress.exceptions.StaticError;
import com.sun.fortress.nodes.Component;
import com.sun.fortress.repository.FortressRepository;

import edu.rice.cs.plt.iter.IterUtil;

/** Gives the repository the facts of each component, from the tree that the code generator is about to be given. */
public class PublishPhase extends Phase {

    private final FortressRepository repository;

    public PublishPhase(Phase parentPhase, FortressRepository repository) {
        super(parentPhase);
        this.repository = repository;
    }

    @Override
    public AnalyzeResult execute() throws StaticError {
        AnalyzeResult previous = parentPhase.getResult();
        for (Component c : previous.componentIterator()) repository.publish(c.getName(), FactsPublisher.facts(c));
        return new AnalyzeResult(previous.apis(), previous.components(), IterUtil.<StaticError>empty());
    }
}
