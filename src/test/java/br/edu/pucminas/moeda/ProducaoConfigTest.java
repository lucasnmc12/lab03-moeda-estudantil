package br.edu.pucminas.moeda;

import br.edu.pucminas.moeda.repositorio.UsuarioRepository;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.boot.test.web.server.LocalServerPort;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.test.context.ActiveProfiles;
import java.net.URI;
import java.net.http.*;
import static org.junit.jupiter.api.Assertions.*;

@SpringBootTest(webEnvironment=SpringBootTest.WebEnvironment.RANDOM_PORT,properties={
    "DB_URL=jdbc:h2:mem:producao-test;DB_CLOSE_DELAY=-1", "DB_USER=sa", "DB_PASSWORD=teste",
    "SMTP_HOST=127.0.0.1", "SMTP_USER=teste", "SMTP_PASSWORD=teste", "SMTP_FROM=moeda@teste.local",
    "DEMO_PROFESSOR_EMAIL=professor@nuvem.teste", "DEMO_PROFESSOR_PASSWORD=SenhaExclusivaTeste123!",
    "moeda.jobs.ativos=false"
})
@ActiveProfiles({"prod","demo"})
class ProducaoConfigTest {
    @LocalServerPort int porta;
    @Autowired UsuarioRepository usuarios;
    @Autowired PasswordEncoder encoder;

    @Test void sessaoTemCookieSeguroEProfessorUsaCredenciaisConfiguradas() throws Exception {
        var request=HttpRequest.newBuilder(URI.create("http://127.0.0.1:"+porta+"/entrar")).GET().build();
        var resposta=HttpClient.newHttpClient().send(request,HttpResponse.BodyHandlers.ofString());
        assertEquals(200,resposta.statusCode());
        assertTrue(resposta.body().contains("_csrf"));
        String cookie=resposta.headers().firstValue("set-cookie").orElseThrow();
        assertTrue(cookie.contains("Secure"),cookie);
        assertTrue(cookie.contains("HttpOnly"),cookie);
        var professor=usuarios.findByEmail("professor@nuvem.teste").orElseThrow();
        assertTrue(encoder.matches("SenhaExclusivaTeste123!",professor.getSenhaHash()));
        assertFalse(usuarios.existsByEmail("professor@demo.local"));
    }
}
