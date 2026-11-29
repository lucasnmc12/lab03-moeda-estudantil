import { defineRailway, image, project, service, volume } from "railway/iac";
// Destino: 05d016e7-b7a2-4f18-950e-4b4be56dfc6f / production.
// Variáveis e credenciais permanecem no provedor, fora deste arquivo.
export const partial = "lab05";
export default defineRailway(() => {
  const dados = volume("web-volume", { region: "us-east4-eqdc4a", sizeMB: 5000 });
  const emails = volume("mailpit-volume", { region: "us-east4-eqdc4a", sizeMB: 5000 });
  const web = service("web", {
    build: { buildEnvironment: "V3", builder: "DOCKERFILE", dockerfilePath: "Dockerfile" },
    healthcheck: "/entrar",
    healthcheckTimeout: 180,
    replicas: { "us-east4-eqdc4a": 1 },
    volumeMounts: { "/app/dados": dados },
    deploy: { restartPolicyType: "ON_FAILURE", restartPolicyMaxRetries: 3 },
  });
  const mailpit = service("mailpit", {
    source: image("axllent/mailpit:v1.34.0"),
    replicas: { "us-east4-eqdc4a": 1 },
    volumeMounts: { "/data": emails },
  });

  return project("moeda-estudantil-lab05", {
    variables: { managed: false },
    resources: [web, dados, mailpit, emails],
  });
});
