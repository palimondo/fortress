/*******************************************************************************
    Copyright 2009, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.scala_src.useful

import com.sun.fortress.nodes._
import com.sun.fortress.scala_src.nodes.Walker

/**
 * A walker over the declarations and expressions of a unit, for whoever looks for one of those. It
 * passes over the types, and over the references to functions and operators, whose lists hold each
 * declaration of the name with its type: neither holds a declaration or an expression but a size's
 * numeral, and in a program of many operators they are nearly all of the checked tree.
 */
class ExpressionWalker extends Walker {
  override def walk(node: Any): Any = node match {
    case _: Type | _: FunctionalRef => node
    case _ => super.walk(node)
  }
}
