from playwright.sync_api import sync_playwright
import pandas as pd
from datetime import datetime  # <-- NOVO IMPORT: Ferramenta do Python para lidar com data e hora

def buscar_vagas_linkedin():
    with sync_playwright() as p:
        navegador = p.chromium.launch(headless=False)
        pagina = navegador.new_page()

        # ======================================================
        # 🎯 ÁREA DE CONFIGURAÇÃO (MUDE AQUI O QUE QUER BUSCAR)
        # ======================================================
        cargo = "Engenheiro de Software"      # Tente mudar para "DevOps", "Engenheiro de Software", etc.
        local = "São Paulo"              # Tente mudar para "Brasil", "Remote", etc.
        # ======================================================

        print(f"🤖 Robô: Buscando vagas para '{cargo}' em '{local}'...")
        
        # O Python troca os espaços por '%20' automaticamente para a URL não quebrar
        cargo_url = cargo.replace(" ", "%20")
        local_url = local.replace(" ", "%20")
        
        # Montamos a URL dinâmica juntando as peças (usando f-string)
        # Nota: O f_TPR=r86400 no final significa "últimas 24 horas" (86400 segundos)
        url = f"https://br.linkedin.com/jobs/search?keywords={cargo_url}&location={local_url}&f_TPR=r86400"
        
        pagina.goto(url)
        pagina.wait_for_timeout(3000) 

        vagas_extraidas = []
        cards_vagas = pagina.locator("div.base-card").all()
        
        print(f"🤖 Robô: Encontrei {len(cards_vagas)} vagas na página!")

        for card in cards_vagas:
            try:
                titulo = card.locator("h3.base-search-card__title").inner_text().strip()
                empresa = card.locator("h4.base-search-card__subtitle").inner_text().strip()
                link = card.locator("a.base-card__full-link").get_attribute("href")
                
                vagas_extraidas.append({
                    "Título da Vaga": titulo,
                    "Empresa": empresa,
                    "Link para Aplicar": link
                })
            except Exception as e:
                pass

        navegador.close()

        if vagas_extraidas:
            print("🤖 Robô: Criando o arquivo CSV com as vagas...")
            
            # --- GERANDO O NOME DO ARQUIVO COM DATA E HORA ---
            # Pega o momento exato de agora e formata ex: 2026-03-29_17h10m
            agora = datetime.now().strftime("%Y-%m-%d_%Hh%Mm") 
            
            # Junta o nome do cargo (trocando espaços por _) com a data/hora
            nome_arquivo = f"vagas_{cargo.replace(' ', '_')}_{agora}.csv"
            
            df = pd.DataFrame(vagas_extraidas)
            df.to_csv(nome_arquivo, index=False, sep=";")
            
            print(f"✅ Missão cumprida! Arquivo '{nome_arquivo}' gerado com sucesso.")
        else:
            print("⚠️ Poxa, não encontrei vagas ou o LinkedIn mudou o layout.")

if __name__ == "__main__":
    buscar_vagas_linkedin()