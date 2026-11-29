package br.edu.pucminas.moeda;

import br.edu.pucminas.moeda.servico.GeradorQrCode;
import com.google.zxing.BinaryBitmap;
import com.google.zxing.MultiFormatReader;
import com.google.zxing.client.j2se.BufferedImageLuminanceSource;
import com.google.zxing.common.HybridBinarizer;
import org.junit.jupiter.api.Test;
import javax.imageio.ImageIO;
import java.io.ByteArrayInputStream;
import static org.junit.jupiter.api.Assertions.*;

class GeradorQrCodeTest {
    private final GeradorQrCode gerador=new GeradorQrCode();

    static String ler(byte[] png) throws Exception {
        var imagem=ImageIO.read(new ByteArrayInputStream(png));
        assertNotNull(imagem);
        var bitmap=new BinaryBitmap(new HybridBinarizer(new BufferedImageLuminanceSource(imagem)));
        return new MultiFormatReader().decode(bitmap).getText();
    }

    @Test void imagemPodeSerLidaEContemExatamenteOCodigoSemPrefixoOuNovoIdentificador() throws Exception {
        String codigo="e9ec8383-fb6b-418f-b63d-238961d001a2";
        byte[] png=gerador.gerarPng(codigo);
        assertEquals(codigo,ler(png));
        assertEquals(codigo,ler(gerador.gerarPng(codigo)));
        assertNotEquals(codigo,ler(gerador.gerarPng("0cd51161-aa53-473a-9980-bcf70a973a92")));
    }

    @Test void rejeitaCodigoAusente() {
        assertThrows(IllegalArgumentException.class,()->gerador.gerarPng(null));
        assertThrows(IllegalArgumentException.class,()->gerador.gerarPng("  "));
    }
}
