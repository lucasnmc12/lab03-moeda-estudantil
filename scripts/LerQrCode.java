import com.google.zxing.BinaryBitmap;
import com.google.zxing.MultiFormatReader;
import com.google.zxing.client.j2se.BufferedImageLuminanceSource;
import com.google.zxing.common.HybridBinarizer;
import javax.imageio.ImageIO;
import java.io.File;

// Verificador de imagens recebidas por SMTP. Não faz parte do JAR da aplicação.
class LerQrCode {
    public static void main(String[] args) throws Exception {
        var imagem=ImageIO.read(new File(args[0]));
        var bitmap=new BinaryBitmap(new HybridBinarizer(new BufferedImageLuminanceSource(imagem)));
        System.out.println(new MultiFormatReader().decode(bitmap).getText());
    }
}
