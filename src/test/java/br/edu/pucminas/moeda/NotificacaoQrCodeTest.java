package br.edu.pucminas.moeda;

import br.edu.pucminas.moeda.servico.*;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.test.context.bean.override.mockito.MockitoSpyBean;
import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.Mockito.*;

class NotificacaoQrCodeTest extends BaseIntegracao {
    @Autowired VantagemService vantagensService;
    @Autowired NotificacaoService entrega;
    @MockitoSpyBean GeradorQrCode qrCode;

    @Test void falhaNoQrMantemPendenciaECodigoOriginalSemRepetirDebito() {
        saldoAluno(100);
        var troca=vantagensService.resgatar(ana.getEmail(),oferta(40).getId());
        doThrow(new IllegalStateException("Falha de geração simulada")).when(qrCode).gerarPng(anyString());
        entrega.entregarPendentes();
        verify(qrCode,times(2)).gerarPng(troca.getCodigo());
        assertEquals(60,alunos.findById(ana.getId()).orElseThrow().getSaldo());
        assertEquals(1,trocas.count());assertEquals(2,notificacoes.count());
        assertTrue(notificacoes.findAll().stream().allMatch(n->n.getEnviadaEm()==null && n.getTentativas()==1));
        assertEquals(troca.getCodigo(),trocas.findAll().getFirst().getCodigo());
    }
}
