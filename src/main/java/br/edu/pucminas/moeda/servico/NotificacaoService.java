package br.edu.pucminas.moeda.servico;
import br.edu.pucminas.moeda.modelo.Notificacao;
import br.edu.pucminas.moeda.modelo.TrocaVantagem;
import br.edu.pucminas.moeda.repositorio.NotificacaoRepository;
import org.springframework.stereotype.Service;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.mail.*;
import org.springframework.mail.javamail.JavaMailSender;
import org.springframework.mail.javamail.MimeMessageHelper;
import org.springframework.core.io.ByteArrayResource;
import jakarta.mail.MessagingException;
import org.springframework.transaction.support.TransactionTemplate;
import org.springframework.transaction.PlatformTransactionManager;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
@Service
public class NotificacaoService {
    private static final Logger LOG=LoggerFactory.getLogger(NotificacaoService.class);
    private final NotificacaoRepository notificacoes;
    private final JavaMailSender sender;
    private final TransactionTemplate transacao;
    private final String remetente;
    private final GeradorQrCode qrCode;
    public NotificacaoService(NotificacaoRepository notificacoes, JavaMailSender sender, PlatformTransactionManager manager,
            @Value("${moeda.email.remetente}") String remetente, GeradorQrCode qrCode) {
        this.notificacoes=notificacoes; this.sender=sender; this.transacao=new TransactionTemplate(manager); this.remetente=remetente;
        this.qrCode=qrCode;
    }
    public void entregarPendentes() {
        for (Notificacao pendente:notificacoes.findTop20ByEnviadaEmIsNullOrderByTentativasAscIdAsc()) {
            transacao.executeWithoutResult(status -> {
                Notificacao mensagem=notificacoes.bloquear(pendente.getId()).orElseThrow();
                if (mensagem.getEnviadaEm()!=null) return;
                try { enviar(mensagem); mensagem.registrarEnvio(); }
                catch (MailException | MessagingException | IllegalStateException exception) {
                    mensagem.registrarFalha();
                    LOG.warn("Falha na preparação ou entrega do email. Notificação {} permanece pendente (tentativa {}).",mensagem.getId(),mensagem.getTentativas());
                }
            });
        }
    }
    private void enviar(Notificacao mensagem) throws MessagingException {
        if (mensagem.getTransacao() instanceof TrocaVantagem troca) {
            byte[] png=qrCode.gerarPng(troca.getCodigo());
            var email=sender.createMimeMessage();
            var helper=new MimeMessageHelper(email,true,"UTF-8");
            helper.setFrom(remetente); helper.setTo(mensagem.getDestinatario());
            helper.setSubject(mensagem.getAssunto()); helper.setText(mensagem.getTexto(),false);
            helper.addAttachment("cupom-"+troca.getCodigo()+".png",new ByteArrayResource(png),"image/png");
            sender.send(email);
        } else {
            SimpleMailMessage email=new SimpleMailMessage();
            email.setFrom(remetente); email.setTo(mensagem.getDestinatario());
            email.setSubject(mensagem.getAssunto()); email.setText(mensagem.getTexto());
            sender.send(email);
        }
    }
}
