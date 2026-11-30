package br.edu.pucminas.moeda.config;
import br.edu.pucminas.moeda.modelo.*;
import br.edu.pucminas.moeda.repositorio.*;
import org.springframework.context.annotation.*;
import org.springframework.boot.CommandLineRunner;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.beans.factory.annotation.Value;
@Configuration @Profile("demo")
public class DadosDemo {
    @Bean CommandLineRunner dados(InstituicaoEnsinoRepository instituicoes, UsuarioRepository usuarios,
            ProfessorRepository professores, PasswordEncoder encoder,
            @Value("${moeda.demo.professor-email:professor@demo.local}") String email,
            @Value("${moeda.demo.professor-senha:Professor123!}") String senha) {
        return args -> {
            InstituicaoEnsino instituicao=instituicoes.findAll().stream().findFirst()
                .orElseGet(() -> instituicoes.save(new InstituicaoEnsino("Instituição de demonstração")));
            if (!usuarios.existsByEmail(email)) {
                professores.save(new Professor("Professor de demonstração",email,encoder.encode(senha),"52998224725","Computação",instituicao));
            }
        };
    }
}
