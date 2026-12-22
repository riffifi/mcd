import ru.local.mcd.CartonPatterns;
import java.io.*;
public class CheckCarton {
 public static void main(String[] args)throws Exception{
    DataInputStream input=new DataInputStream(new BufferedInputStream(System.in));
    int[] pix=new int[25600];
    for(int id;(id=input.read())!=-1;){
        for(int i=0;i<pix.length;i++)pix[i]=input.readInt();
        System.out.println(id+" "+CartonPatterns.match(pix));
    }
 }
}
