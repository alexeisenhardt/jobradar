# JobRadar — Portfolio-project

Dit document beschrijft een idee voor een portfolio-project om hands-on ervaring op te doen met Terraform, Docker, GitHub Actions en de Gemini API op Google Cloud Platform. Het project is bewust simpel gehouden: de nadruk ligt op de infrastructuur en het deployment-proces, niet op complexe applicatielogica.

## Applicatie

JobRadar is een kleine API die vacatureteksten analyseert met Gemini. Een gebruiker stuurt een vacaturetekst op, en de API geeft gestructureerd terug welke skills gevraagd worden, wat het seniorityniveau is en of het remote, hybride of op locatie is.

De applicatie is één Python-service gebouwd met FastAPI. Het heeft twee endpoints: een health-check en een endpoint dat een vacaturetekst accepteert, deze doorstuurt naar de Gemini API, en het gestructureerde antwoord teruggeeft als JSON. De service draait als container op Cloud Run.

## Infrastructuur

Alle infrastructuur wordt beheerd met Terraform. De configuratie omvat een Cloud Run-service, een Secret Manager-secret voor de Gemini API-key en een Artifact Registry-repository voor de Docker-image. Dat zijn een handvol Terraform-bestanden die de volledige omgeving van scratch opbouwen.

De service wordt verpakt in een Docker-container via een Dockerfile in de repository.

## CI/CD

Twee GitHub Actions-workflows automatiseren het proces. Bij een pull request wordt de Docker-build gevalideerd en een Terraform plan gegenereerd. Bij een merge naar `main` wordt de image gebouwd, gepusht naar Artifact Registry en de infrastructuur bijgewerkt via Terraform apply. Authenticatie met GCP verloopt via Workload Identity Federation, zonder langlevende sleutels.

## Stack

Python, Terraform, Docker, GitHub Actions. Één service, één container, een handvol Terraform-bestanden.
