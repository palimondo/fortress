import com.sun.fortress.repository.JavaDBRepository;
/** The team's JavaDBRepository, as it stands: connect, ask what it holds, disconnect. */
public class TryDB {
  public static void main(String[] a) throws Exception {
    JavaDBRepository r = new JavaDBRepository();
    r.connect(); System.out.println("connected");
    try { System.out.println("apis: " + r.apis()); } catch (Throwable t) { System.out.println("apis: " + t); }
    try { System.out.println("components: " + r.components()); } catch (Throwable t) { System.out.println("components: " + t); }
    r.disconnect(); System.out.println("disconnected");
  }
}
