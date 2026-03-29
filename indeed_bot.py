from playwright.sync_api import sync_playwright
import pandas as pd
from datetime import datetime

def buscar_vagas_indeed():
    with sync_playwright() as p:
        navegador = p.chromium.launch(headless=False)
        pagina = navegador.new_page()

        # ======================================================
        # 🎯 ÁREA DE CONFIGURAÇÃO (MUDE AQUI O QUE QUER BUSCAR)
        # ======================================================
        cargo = "Desenvolvedor Python"      
        local = "Brasil"              
        # ======================================================

        print(f"🤖 Robô: Tentando invadir o Indeed para buscar '{cargo}' em '{local}'...")
        
        # O Indeed troca os espaços por '+' na URL
        cargo_url = cargo.replace(" ", "+")
        local_url = local.replace(" ", "+")
        
        url = f"https://br.indeed.com/jobs?q={cargo_url}&l={local_url}"
        
        pagina.goto(url)
        
        # Damos um tempo maior aqui caso apareça o Captcha (para você tentar clicar manualmente)
        print("🤖 Robô: Esperando carregar (Se aparecer um Captcha, tente clicar rápido!)...")
        pagina.wait_for_timeout(5000) 

        vagas_extraidas = []
        
        # O Indeed costuma colocar as vagas dentro dessa classe
        cards_vagas = pagina.locator(".job_seen_beacon").all()
        
        print(f"🤖 Robô: Encontrei {len(cards_vagas)} possíveis vagas na tela!")

        for card in cards_vagas:
            try:
                # Extraindo os dados (o Indeed usa 'data-testid' que é ótimo para robôs)
                titulo = card.locator("h2.jobTitle").inner_text().strip()
                empresa = card.locator("[data-testid='company-name']").inner_text().strip()
                
                # Pegando a metade do link e juntando com o site principal
                link_parcial = card.locator("h2.jobTitle a").get_attribute("href")
                link_completo = f"https://br.indeed.com{link_parcial}"
                
                vagas_extraidas.append({
                    "Título da Vaga": titulo,
                    "Empresa": empresa,
                    "Link para Aplicar": link_completo
                })
            except Exception as e:
                # Pula se não conseguir extrair de algum card específico
                pass

        navegador.close()

        if vagas_extraidas:
            print("🤖 Robô: Sucesso! Criando o arquivo CSV...")
            agora = datetime.now().strftime("%Y-%m-%d_%Hh%Mm") 
            nome_arquivo = f"indeed_vagas_{cargo.replace(' ', '_')}_{agora}.csv"
            
            df = pd.DataFrame(vagas_extraidas)
            df.to_csv(nome_arquivo, index=False, sep=";")
            
            print(f"✅ Missão cumprida! Arquivo '{nome_arquivo}' gerado.")
        else:
            print("⚠️ Poxa, não encontrei vagas. Provavelmente o Indeed bloqueou nosso robô ou mudou o layout (Cloudflare).")

if __name__ == "__main__":
    buscar_vagas_indeed()