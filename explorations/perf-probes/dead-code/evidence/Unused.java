import java.io.*; import java.nio.file.*; import java.util.*; import java.util.stream.*;
import org.objectweb.asm.*;
/** Members of the compiled classes under args[0] that no class refers to, by name and descriptor through the class's hierarchy; string constants that hold the name are noted. */
public class Unused {
  static class C { String name, sup; String[] itf; String src; boolean synth; Map<String,Integer> members=new LinkedHashMap<>(); Set<String> consts=new HashSet<>(); int access; }
  static Map<String,C> cs=new HashMap<>();
  static Map<String,Set<String>> refs=new HashMap<>(); // name+desc -> owners
  static Set<String> classRefs=new HashSet<>(); static Set<String> strings=new HashSet<>();
  static void ref(String o,String m,String from){ refs.computeIfAbsent(m,k->new HashSet<>()).add(o); }
  static void cref(String c,String from){ if(c==null) return; while(c.startsWith("[")) c=c.substring(1); if(c.startsWith("L")&&c.endsWith(";")) c=c.substring(1,c.length()-1); if(!c.equals(from)) classRefs.add(c); }
  static Set<String> up(String n){ Set<String> r=new LinkedHashSet<>(); Deque<String> q=new ArrayDeque<>(); q.add(n); while(!q.isEmpty()){ String x=q.poll(); if(x==null||!r.add(x)) continue; C c=cs.get(x); if(c!=null){ q.add(c.sup==null?"java/lang/Object":c.sup); for(String i:c.itf) q.add(i);} } return r; }
  static Map<String,Set<String>> ext=new HashMap<>();
  static Set<String> extMembers(String n){ return ext.computeIfAbsent(n,k->{ Set<String> r=new HashSet<>(); try{ Class<?> k2=Class.forName(k.replace('/','.'),false,Unused.class.getClassLoader()); Deque<Class<?>> q=new ArrayDeque<>(); q.add(k2); while(!q.isEmpty()){ Class<?> x=q.poll(); for(java.lang.reflect.Method m:x.getDeclaredMethods()) r.add(m.getName()+Type.getMethodDescriptor(m)); if(x.getSuperclass()!=null) q.add(x.getSuperclass()); q.addAll(Arrays.asList(x.getInterfaces())); } }catch(Throwable t){ r.add("?"+t); } return r; }); }
  public static void main(String[] a) throws Exception {
    List<Path> fs; try(Stream<Path> s=Files.walk(Paths.get(a[0]))){ fs=s.filter(p->p.toString().endsWith(".class")).collect(Collectors.toList()); }
    for(Path p:fs){ ClassReader r=new ClassReader(Files.readAllBytes(p)); C c=new C();
      r.accept(new ClassVisitor(Opcodes.ASM9){
        public void visit(int v,int acc,String n,String sg,String su,String[] it){ c.name=n;c.sup=su;c.itf=it==null?new String[0]:it;c.access=acc; cs.put(n,c); cref(su,n); for(String i:c.itf) cref(i,n);}
        public void visitSource(String s,String d){ c.src=s; }
        public FieldVisitor visitField(int acc,String n,String d,String sg,Object v){ if((acc&Opcodes.ACC_SYNTHETIC)==0) { c.members.put(n+" "+d,acc); if(v!=null) c.consts.add(n+" "+d);} return null; }
        public MethodVisitor visitMethod(int acc,String n,String d,String sg,String[] ex){ if((acc&(Opcodes.ACC_SYNTHETIC|Opcodes.ACC_BRIDGE))==0) c.members.put(n+d,acc); final String self=n+d;
          return new MethodVisitor(Opcodes.ASM9){
            public void visitMethodInsn(int op,String o,String mn,String md,boolean i){ if(!(o.equals(c.name)&&self.equals(mn+md))) ref(o,mn+md,c.name); cref(o,c.name);}
            public void visitFieldInsn(int op,String o,String fn,String fd){ ref(o,(op==Opcodes.PUTFIELD||op==Opcodes.PUTSTATIC?"W:":"")+fn+" "+fd,c.name); cref(o,c.name);}
            public void visitTypeInsn(int op,String t){ cref(t,c.name);}
            public void visitLdcInsn(Object o){ if(o instanceof String) strings.add((String)o); else if(o instanceof Type) cref(((Type)o).getInternalName(),c.name);}
            public void visitInvokeDynamicInsn(String nn,String dd,Handle h,Object... as){ for(Object o:as){ if(o instanceof Handle){Handle x=(Handle)o; if(x.getTag()<=4) ref(x.getOwner(),x.getName()+" "+x.getDesc(),c.name); else ref(x.getOwner(),x.getName()+x.getDesc(),c.name);} else if(o instanceof String) strings.add((String)o);} }
          }; }
      },0); }
    Set<String> words=new HashSet<>(); for(String s:strings) for(String w:s.split("[^A-Za-z_0-9$]+")) { words.add(w); for(String z:w.split("\\$")) words.add(z);} 
    // children
    Map<String,Set<String>> anc=new HashMap<>(); for(String n:cs.keySet()) anc.put(n,up(n));
    List<String> out=new ArrayList<>();
    for(C c:cs.values()){
      boolean constantsHolder=false;
      if(!classRefs.contains(c.name)) out.add("CLASS\t"+c.src+"\t"+c.name.replace("com/sun/fortress/","")+"\t"+(words.contains(c.name.substring(c.name.lastIndexOf('/')+1))?"string":""));
      for(Map.Entry<String,Integer> e:c.members.entrySet()){ String m=e.getKey(); int acc=e.getValue(); boolean fld=m.contains(" ");
        String nm=fld?m.substring(0,m.indexOf(' ')):m.substring(0,m.indexOf('('));
        if(nm.startsWith("<")&&!nm.equals("<init>")) continue;
        Set<String> os=refs.getOrDefault(m,Collections.emptySet()); boolean used=false;
        for(String o:os){ if(o.equals(c.name)||anc.get(c.name).contains(o)||(anc.containsKey(o)&&anc.get(o).contains(c.name))){used=true;break;} }
        // through a class below c that implements an interface naming the member
        if(!used&&!fld&&!os.isEmpty()&&(acc&Opcodes.ACC_STATIC)==0&&!nm.equals("<init>")){ for(String d:cs.keySet()) if(anc.get(d).contains(c.name)) { for(String o:os) if(anc.get(d).contains(o)){used=true;break;} if(used)break;} }
        if(used) continue;
        if(!fld&&(acc&Opcodes.ACC_STATIC)==0&&!nm.equals("<init>")){ boolean over=false; for(String s:anc.get(c.name)) if(!cs.containsKey(s)&&extMembers(s).contains(m)) {over=true;break;} if(over) continue; }
        boolean w=false; if(fld){ Set<String> ws=refs.getOrDefault("W:"+m,Collections.emptySet()); w=ws.contains(c.name)||!ws.isEmpty(); }
        out.add((fld?"FIELD":"METHOD")+"\t"+c.src+"\t"+c.name.replace("com/sun/fortress/","")+"\t"+m+"\t"+((acc&Opcodes.ACC_PRIVATE)!=0?"private ":"")+(c.consts.contains(m)?"constant ":"")+(w?"written ":"")+(words.contains(nm)?"string":""));
      } }
    Collections.sort(out); for(String s:out) System.out.println(s);
  }
}
