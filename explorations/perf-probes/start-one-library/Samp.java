import java.util.*;
public class Samp {
  static String cat(StackTraceElement[] s){
    // innermost matching wins, in the order from top
    boolean stamp=false, load=false, read=false; String clinit=null, top=null;
    for (StackTraceElement e: s){ String c=e.getClassName(), m=e.getMethodName();
      if (m.equals("defineClass0")||m.equals("defineClass1")) return "define (JVM parses the class)";
      if (m.equals("readResource")) read=true;
      if (c.endsWith("Stamping")||m.startsWith("instantiate")) stamp=true;
      if (c.endsWith("InstantiatingClassloader")&&m.startsWith("loadClass")) load=true; 
      if (c.endsWith("ProgramParts")) return "ProgramParts check";
      if (load||stamp) break; }
    if (read) return "read template from jar";
    if (stamp) return "stamp instance (ASM)";
    if (load) return "loader, other";
    for (StackTraceElement e: s) if (e.getMethodName().equals("<clinit>")) {
       return "initialisers/link/verify"; }
    for (StackTraceElement e: s) if (e.getMethodName().equals("initializeInRootTask")) return "root task other";
    return "other";
  }
  static String outer(StackTraceElement[] s){ String r="-"; for (StackTraceElement e: s) if (e.getMethodName().equals("<clinit>")) r=e.getClassName(); 
    return r; }
  public static void main(String[] a) throws Exception {
    final Map<String,Integer> n=new TreeMap<>(), o=new TreeMap<>();
    final Thread me=Thread.currentThread(); final long t0=System.nanoTime();
    Thread t=new Thread(() -> { try { while(true){ 
        Thread best=null; StackTraceElement[] bs=null;
        for (Map.Entry<Thread,StackTraceElement[]> e: Thread.getAllStackTraces().entrySet()) {
          Thread th=e.getKey(); if (th==Thread.currentThread()||th.getState()!=Thread.State.RUNNABLE) continue;
          boolean f=false; for (StackTraceElement x: e.getValue()) if (x.getClassName().contains("fortress")) f=true;
          if (f) { best=th; bs=e.getValue(); } }
        synchronized(n){ String k=bs==null?"none runnable":cat(bs); n.merge(k,1,Integer::sum); if(bs!=null) o.merge(outer(bs),1,Integer::sum);} 
        Thread.sleep(4);} } catch(InterruptedException e){} });
    t.setDaemon(true); t.start();
    Runtime.getRuntime().addShutdownHook(new Thread(() -> { synchronized(n){ int s=0; for(int v:n.values()) s+=v; long ms=(System.nanoTime()-t0)/1000000;
      System.err.println("ms "+ms+" samples "+s); for (var e:n.entrySet()) System.err.printf("  %5d ms  %s%n", e.getValue()*ms/s, e.getKey());
      for (var e:o.entrySet()) System.err.printf("     outermost init %5d ms  %s%n", e.getValue()*ms/s, e.getKey()); }}));
    com.sun.fortress.runtimeSystem.MainWrapper.main(a);
  }
}
