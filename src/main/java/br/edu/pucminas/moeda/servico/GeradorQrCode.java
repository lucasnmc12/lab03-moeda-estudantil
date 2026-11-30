package br.edu.pucminas.moeda.servico;

import com.google.zxing.BarcodeFormat;
import com.google.zxing.EncodeHintType;
import com.google.zxing.WriterException;
import com.google.zxing.client.j2se.MatrixToImageWriter;
import com.google.zxing.qrcode.QRCodeWriter;
import org.springframework.stereotype.Service;
import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.util.Map;

@Service
public class GeradorQrCode {
    public byte[] gerarPng(String codigo) {
        if (codigo==null || codigo.isBlank()) throw new IllegalArgumentException("Informe o código do cupom.");
        try {
            var matriz=new QRCodeWriter().encode(codigo,BarcodeFormat.QR_CODE,320,320,
                Map.of(EncodeHintType.CHARACTER_SET,"UTF-8",EncodeHintType.MARGIN,4));
            var imagem=new ByteArrayOutputStream();
            MatrixToImageWriter.writeToStream(matriz,"PNG",imagem);
            return imagem.toByteArray();
        } catch (WriterException | IOException exception) {
            throw new IllegalStateException("Não foi possível gerar o QR Code do cupom.",exception);
        }
    }
}
