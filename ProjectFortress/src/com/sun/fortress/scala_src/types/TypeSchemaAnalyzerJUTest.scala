/*******************************************************************************
    Copyright 2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.scala_src.types

import _root_.junit.framework._
import _root_.junit.framework.Assert._
import com.sun.fortress.nodes._
import com.sun.fortress.scala_src.nodes._
import com.sun.fortress.scala_src.useful.Lists.toJavaList
import com.sun.fortress.scala_src.useful.Options._
import com.sun.fortress.scala_src.useful.STypesUtil._
import com.sun.fortress.scala_src.useful.TypeParser
import com.sun.fortress.nodes_util.{NodeFactory => NF}

class TypeSchemaAnalyzerJUTest extends TestCase {
  
  def typeAnalyzer(str:String) = TypeParser.parse(TypeParser.typeAnalyzer, str).get
  def overloadingSet(str: String) = TypeParser.parse(TypeParser.overloadingSet, str).get
  def typeSchema(str: String) = TypeParser.parse(TypeParser.typeSchema, str).get
  def typeSchemaAnalyzer(str: String) = new TypeSchemaAnalyzer()(typeAnalyzer(str))
  
  val basicTsa = typeSchemaAnalyzer("""{
    trait Aa,
    trait Bb extends {Aa},
    trait Eq[T],
    trait List[T],
    trait Array[T],
    trait ArrayList[T] extends {List[T], Array[T]},
    trait Zz extends {Eq[Zz]},
    trait String extends {Eq[String]} excludes {Zz}
  }""")
  
  def testRenaming() = {
    val tsa = typeSchemaAnalyzer("{trait Eq[T]}")
    
    {
      val t1 = typeSchema("[T]T")
      val t2 = typeSchema("[U]U")
      assertTrue(tsa.subtypeED(t1, t2))
      assertTrue(tsa.subtypeED(t2, t1))
    }
    
    {
      val t1 = typeSchema("[T extends {Eq[T]}]T")
      val t2 = typeSchema("[U extends {Eq[U]}]U")
      assertTrue(tsa.subtypeED(t1, t2))
      assertTrue(tsa.subtypeED(t2, t1))
    }
    
    {
      val t1 = typeSchema("[T extends {Eq[U]}, U extends {Eq[T]}](T, U)")
      val t2 = typeSchema("[A extends {Eq[B]}, B extends {Eq[A]}](A, B)")
      assertTrue(tsa.subtypeED(t1, t2))
      assertTrue(tsa.subtypeED(t2, t1))
    }
  }
  
  def testSubtypeUA() = {
    val tsa = basicTsa
    
    {
      val t1 = typeSchema("[T]() -> T").asInstanceOf[ArrowType]
      val t2 = typeSchema("() -> Object").asInstanceOf[ArrowType]
      assertTrue(tsa.subtypeUA(t1, t2))
      assertFalse(tsa.subtypeUA(t2, t1))
    }
    
    {
      val t1 = typeSchema("[T] List[T] -> ()").asInstanceOf[ArrowType]
      val t2 = typeSchema("[T] ArrayList[T] -> ()").asInstanceOf[ArrowType]
      assertTrue(tsa.subtypeUA(t1, t2))
      assertFalse(tsa.subtypeUA(t2, t1))
    }
    
    {
      val t1 = typeSchema("[T extends {Eq[T]}]() -> List[T]").asInstanceOf[ArrowType]
      val t2 = typeSchema("[T extends {Zz}]() -> List[T]").asInstanceOf[ArrowType]
      val t3 = typeSchema("() -> List[Zz]").asInstanceOf[ArrowType]
      assertFalse(tsa.subtypeUA(t1, t2))
      assertFalse(tsa.subtypeUA(t2, t1))
      
      assertTrue(tsa.subtypeUA(t1, t3))
      assertFalse(tsa.subtypeUA(t3, t1))
      
      assertTrue(tsa.subtypeUA(t2, t3))
      assertFalse(tsa.subtypeUA(t3, t2))
    }
  }
  
  
  def testSubtypeED() = {
    val tsa = basicTsa
    
    {
      val t1 = typeSchema("[T]T")
      val t2 = typeSchema("Object")
      assertTrue(tsa.subtypeED(t1, t2))
      assertTrue(tsa.subtypeED(t2, t1))
    }
    {
      val t1 = typeSchema("[T]ArrayList[T]")
      val t2 = typeSchema("[T]List[T]")
      assertTrue(tsa.subtypeED(t1, t2))
    }
    {
      val t1 = typeSchema("[T extends {Zz}]Array[T]")
      val t2 = typeSchema("[T extends {Eq[T]}] Array[T]")
      assertFalse(tsa.subtypeED(t1, t2))
      val t3 = typeSchema("Array[Zz]")
      assertTrue(tsa.subtypeED(t3, t2))
    }
  }
  
  /** MAGIC! WHOOOOOSSSHHHHH! */
  private def ln: String = "test on line %d"
    .format(Thread.currentThread().getStackTrace()(2).getLineNumber())
  
  def testExistentialReduction() = {
    val tsa = basicTsa
    val testCases = List[(String, String, String, String)](
      // (unique message for debugging, t1, t2, expected reduced meet)
      // - the expected reduced meet is Some/None according to result of
      //   existentialReduction
      
      // Between two base types, using polymorphic exclusion.
      (ln, "[T]ArrayList[T]", "[S]List[S]",
           "[T]ArrayList[T]"),
      (ln, "[T]ArrayList[T]", "[T]List[T]",
           "[T]ArrayList[T]"),
      (ln, "[T extends {Aa}]ArrayList[T]", "[S]List[S]",
           "[T extends {Aa}]ArrayList[T]"),
      (ln, "[T]ArrayList[T]", "[S extends {Aa}]List[S]",
           "[T extends {Aa}]ArrayList[T]"),
      (ln, "[T extends {Aa}]ArrayList[T]", "[S extends {Bb}]List[S]",
           "[T extends {Bb}]ArrayList[T]"),
      (ln, "[T extends {Aa}]ArrayList[T]", "[S extends {Bb}]List[S]",
           "[T extends {Bb}]ArrayList[T]"),
      
      // Same but with tuple types.
      (ln, "[T](ArrayList[T], Aa)", "[T](List[T], Bb)",
           "[T](ArrayList[T], Bb)"),
      (ln, "[T,U](ArrayList[T], List[U])", "[T,U](List[T], ArrayList[U])",
           "[T,U](ArrayList[T], ArrayList[U])"),
      (ln, "[T extends {Aa}](ArrayList[T], Aa)", "[T extends {Bb}](List[T], Bb)",
           "[T extends {Bb}](ArrayList[T], Bb)"),
      
      // Between two type variables
      (ln, "[T]T", "[T]T", "[T]T"),
      (ln, "[T extends {Aa}]T", "[T extends {Bb}]T",
           "[T extends {Bb}]T")
      
      /* DOESN'T WORK YET
      (ln, "[T, U extends {List[T]}]U",
          "[T extends {List[U]}, U extends {Zz}]T",
          "[T extends {Zz}, U extends {List[T]}]U"),
      (ln, "[T extends {Bb}, U extends {List[T]}]U",
          "[T extends {ArrayList[U]}, U extends {Aa}]T",
          "[T extends {Zz}, U extends {List[T]}]U"),
       
      (ln, "[T extends {Zz}]T", "[T extends {String}]T", Some("BOTTOM")),
      (ln, "[T extends {Zz}]List[T]", "[T extends {String}]List[T]",
          Some("BOTTOM")),
      (ln, "[T extends {Zz}]List[T]", "[T extends {String}]ArrayList[T]",
          Some("BOTTOM"))
      */
    )
    
    // Test each one.
    for ((msg, sT1, sT2, sMeet) <- testCases) {
      val reducedMeet = tsa.meetED(typeSchema(sT1), typeSchema(sT2))
      val expectedMeet = typeSchema(sMeet)
      assertTrue("%s (reduced meet is not equal to expected)".format(msg),
                 tsa.equivalentED(reducedMeet, expectedMeet))
    }
  }

  /** A type is compared only with the types of its outline, not with every type before it. */
  def testRemoveDuplicatesComparesOnlyTypesOfOneOutline() = {
    class CountingAnalyzer extends TypeSchemaAnalyzer()(basicTsa.ta) {
      var comparisons = 0
      override def syntacticEq(s: Type, t: Type): Boolean = { comparisons += 1; super.syntacticEq(s, t) }
    }
    val tsa = new CountingAnalyzer
    val names = List("Aa", "Bb", "Zz", "String")
    def written(): List[Type] = for (l <- names; r <- names) yield typeSchema("(%s, %s) -> Aa".format(l, r))
    val ts = written()
    assertEquals("each type is kept once, in its place", ts, tsa.removeDuplicates(ts ++ written()))
    assertTrue("%d types of %d outlines take %d comparisons".format(2 * ts.size, ts.size, tsa.comparisons),
               tsa.comparisons <= ts.size)
  }

  /** Two types with static parameters are alike where they are the same but for the names of those parameters. */
  def testTypesAlikeButForTheNamesOfTheirStaticParameters() = {
    val tsa = basicTsa
    def alike(s: Type, t: Type) = {
      val answer = tsa.syntacticEq(s, t)
      assertEquals("the two the other way round have the same answer", answer, tsa.syntacticEq(t, s))
      answer
    }
    def written(s: String, t: String) = alike(typeSchema(s), typeSchema(t))
    assertTrue("a type with a type parameter is like itself", written("[T]List[T]", "[T]List[T]"))
    assertTrue("the parameter's name does not count", written("[T]List[T]", "[U]List[U]"))
    assertTrue("nor in a bound, or where the two write the same names for different parameters",
               written("[T extends {Eq[T]}, U]T -> List[U]", "[U extends {Eq[U]}, T]U -> List[T]"))
    assertFalse("another bound", written("[T extends {Aa}]List[T]", "[T extends {Bb}]List[T]"))
    assertFalse("another order of the parameters", written("[T, U](T, U)", "[T, U](U, T)"))
    assertFalse("another number of parameters", written("[T]List[T]", "[T, U]List[T]"))
    assertFalse("a name that one of the two does not bind", written("[T](T, U)", "[U](U, U)"))
    assertFalse("a type without static parameters", written("[T]List[T]", "List[T]"))

    def overOperator(op: String): Type = {
      val param = SStaticParam(NF.makeSpanInfo(NF.typeSpan), 0, NF.makeOp(NF.typeSpan, op), Nil, Nil, None, false, SKindOp(), false)
      insertStaticParams(NF.makeTraitType(NF.typeSpan, "Box", toJavaList(List(staticParamToArg(param)))), List(param))
    }
    assertTrue("a parameter that names an operator", alike(overOperator("ODOT"), overOperator("OPLUS")))
    assertFalse("an operator's name beside a type", alike(overOperator("ODOT"), typeSchema("[T]Box[T]")))

    def lifted(t: Type): Type = insertStaticParams(clearStaticParams(t), getStaticParams(t).map {
      case SStaticParam(i, v, x, e, d, dim, a, k, _) => SStaticParam(i, v, x, e, d, dim, a, k, true) })
    assertTrue("a parameter lifted from the declaring trait", alike(lifted(typeSchema("[T]List[T]")), lifted(typeSchema("[U]List[U]"))))
    assertFalse("a lifted parameter beside one that is not", alike(lifted(typeSchema("[T]List[T]")), typeSchema("[T]List[T]")))

    def under(name: String, bound: String): Type = {
      val x = NF.makeId(NF.typeSpan, name)
      val constraint: WhereConstraint = new WhereExtends(NF.makeSpanInfo(NF.typeSpan), x,
                                                         toJavaList(List(typeSchema(bound).asInstanceOf[BaseType])))
      typeSchema("[" + name + "]List[" + name + "] -> Aa") match {
        case SArrowType(i, d, r, e, io, m) =>
          NF.makeArrowType(NF.typeSpan, false, d, r, e, i.getStaticParams,
                           some(NF.makeWhereClause(NF.typeSpan, toJavaList(List[WhereBinding]()), toJavaList(List(constraint)))), m)
      }
    }
    assertTrue("the same where clause over another name", alike(under("T", "Aa"), under("U", "Aa")))
    assertFalse("another where clause", alike(under("T", "Aa"), under("T", "Bb")))
    assertFalse("a where clause beside none", alike(under("T", "Aa"), typeSchema("[T]List[T] -> Aa")))
  }

  def testRemoveDuplicatesDropsATypeWithATypeParameterWrittenAgain() = {
    val ts = List("[T]List[T] -> T", "List[Aa] -> Aa", "[T extends {Aa}]List[T] -> T").map(typeSchema(_))
    assertEquals(ts, basicTsa.removeDuplicates(ts ++ List(typeSchema("[U]List[U] -> U")) ++ ts))
  }
}
