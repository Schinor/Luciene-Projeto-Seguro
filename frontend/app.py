import streamlit as st
import requests
import pandas as pd

# URL base da sua API FastAPI
API_URL = "http://127.0.0.1:8000/api"

st.title("Dashboard de Seguros")

st.sidebar.title("Navegação")
page = st.sidebar.selectbox("Escolha uma página", ["Home", "Endereços", "Usuários", "Corretores", "Planos de Seguro", "Seguros", "Propostas", "Apólices", "Reembolsos"])

if page == "Home":
    st.header("Bem-vindo ao Dashboard de Seguros")
    st.write("Use a barra lateral para navegar entre as diferentes seções.")

elif page == "Endereços":
    st.header("Gerenciar Endereços")

    # Formulário para adicionar novo endereço
    with st.form("add_endereco_form"):
        st.subheader("Adicionar Novo Endereço")
        cep = st.text_input("CEP")
        logradouro = st.text_input("Logradouro")
        numero = st.text_input("Número")
        complemento = st.text_input("Complemento")
        bairro = st.text_input("Bairro")
        cidade = st.text_input("Cidade")
        estado = st.text_input("Estado")
        submitted = st.form_submit_button("Adicionar")

        if submitted:
            endereco_data = {
                "cep": cep,
                "logradouro": logradouro,
                "numero": numero,
                "complemento": complemento,
                "bairro": bairro,
                "cidade": cidade,
                "estado": estado,
                "endereco_id": 0  # O ID será gerado pelo banco de dados
            }
            try:
                response = requests.post(f"{API_URL}/enderecos/", json=endereco_data)
                if response.status_code == 200:
                    st.success("Endereço adicionado com sucesso!")
                else:
                    st.error(f"Erro ao adicionar endereço: {response.text}")
            except requests.exceptions.RequestException as e:
                st.error(f"Erro de conexão: {e}")


    # Exibir endereços existentes
    st.subheader("Endereços Cadastrados")
    try:
        response = requests.get(f"{API_URL}/enderecos/")
        if response.status_code == 200:
            enderecos = response.json()
            if enderecos:
                df = pd.DataFrame(enderecos)
                st.dataframe(df)
            else:
                st.write("Nenhum endereço cadastrado.")
        else:
            st.error("Erro ao buscar endereços.")
    except requests.exceptions.RequestException as e:
        st.error(f"Erro de conexão: {e}")

# Adicione aqui as outras páginas (Usuários, Corretores, etc.) de forma similar

elif page == "Usuários":
    st.header("Gerenciar Usuários")

    with st.form("add_usuario_form"):
        st.subheader("Adicionar Novo Usuário")
        nome = st.text_input("Nome")
        cpf = st.text_input("CPF")
        # A data de nascimento pode ser um campo de texto ou um date_input
        data_nascimento = st.date_input("Data de Nascimento")
        telefone = st.text_input("Telefone")
        email = st.text_input("Email")
        senha = st.text_input("Senha", type="password")
        endereco_id = st.number_input("ID do Endereço", min_value=1, step=1)
        nome_social = st.text_input("Nome Social (Opcional)")
        
        submitted = st.form_submit_button("Adicionar")

        if submitted:
            usuario_data = {
                "nome": nome,
                "cpf": int(cpf),
                "data_nascimento": str(data_nascimento),
                "telefone": telefone,
                "email": email,
                "senha": senha,
                "endereco_id": endereco_id,
                "nome_social": nome_social,
                "usuario_id": 0, # Gerado pelo DB
                "reset_token": "",
                "reset_token_expiracao": str(data_nascimento), # Placeholder
                "tus_code": 0
            }
            try:
                response = requests.post(f"{API_URL}/usuarios/", json=usuario_data)
                if response.status_code == 200:
                    st.success("Usuário adicionado com sucesso!")
                else:
                    st.error(f"Erro ao adicionar usuário: {response.text}")
            except requests.exceptions.RequestException as e:
                st.error(f"Erro de conexão: {e}")

    st.subheader("Usuários Cadastrados")
    try:
        response = requests.get(f"{API_URL}/usuarios/")
        if response.status_code == 200:
            usuarios = response.json()
            if usuarios:
                df = pd.DataFrame(usuarios)
                st.dataframe(df)
            else:
                st.write("Nenhum usuário cadastrado.")
        else:
            st.error("Erro ao buscar usuários.")
    except requests.exceptions.RequestException as e:
        st.error(f"Erro de conexão: {e}")


elif page == "Corretores":
    st.header("Gerenciar Corretores")

    with st.form("add_corretor_form"):
        st.subheader("Adicionar Novo Corretor")
        nome_corretor = st.text_input("Nome do Corretor")
        cnpj = st.text_input("CNPJ")
        endereco_id = st.number_input("ID do Endereço", min_value=1, step=1)
        
        submitted = st.form_submit_button("Adicionar")

        if submitted:
            corretor_data = {
                "nome_corretor": nome_corretor,
                "cnpj": int(cnpj),
                "endereco_id": endereco_id,
                "id_corretor": 0 # Gerado pelo DB
            }
            try:
                response = requests.post(f"{API_URL}/corretores/", json=corretor_data)
                if response.status_code == 200:
                    st.success("Corretor adicionado com sucesso!")
                else:
                    st.error(f"Erro ao adicionar corretor: {response.text}")
            except requests.exceptions.RequestException as e:
                st.error(f"Erro de conexão: {e}")

    st.subheader("Corretores Cadastrados")
    try:
        response = requests.get(f"{API_URL}/corretores/")
        if response.status_code == 200:
            corretores = response.json()
            if corretores:
                df = pd.DataFrame(corretores)
                st.dataframe(df)
            else:
                st.write("Nenhum corretor cadastrado.")
        else:
            st.error("Erro ao buscar corretores.")
    except requests.exceptions.RequestException as e:
        st.error(f"Erro de conexão: {e}")

elif page == "Planos de Seguro":
    st.header("Gerenciar Planos de Seguro")

    with st.form("add_plano_form"):
        st.subheader("Adicionar Novo Plano de Seguro")
        nome_plano = st.text_input("Nome do Plano")
        valor_total = st.number_input("Valor Total", min_value=0.0, format="%.2f")
        valor_parcela = st.number_input("Valor da Parcela", min_value=0.0, format="%.2f")
        detalhes = st.text_area("Detalhes")
        
        submitted = st.form_submit_button("Adicionar")

        if submitted:
            plano_data = {
                "nome_plano": nome_plano,
                "valor_total": valor_total,
                "valor_parcela": valor_parcela,
                "detalhes": detalhes,
                "nome_plano_id": 0 # Gerado pelo DB
            }
            try:
                response = requests.post(f"{API_URL}/planos_seguro/", json=plano_data)
                if response.status_code == 200:
                    st.success("Plano de Seguro adicionado com sucesso!")
                else:
                    st.error(f"Erro ao adicionar plano: {response.text}")
            except requests.exceptions.RequestException as e:
                st.error(f"Erro de conexão: {e}")

    st.subheader("Planos Cadastrados")
    try:
        response = requests.get(f"{API_URL}/planos_seguro/")
        if response.status_code == 200:
            planos = response.json()
            if planos:
                df = pd.DataFrame(planos)
                st.dataframe(df)
            else:
                st.write("Nenhum plano de seguro cadastrado.")
        else:
            st.error("Erro ao buscar planos de seguro.")
    except requests.exceptions.RequestException as e:
        st.error(f"Erro de conexão: {e}")

elif page == "Seguros":
    st.header("Gerenciar Seguros")

    tab1, tab2, tab3, tab4 = st.tabs(["Seguro Auto", "Seguro Residencial", "Seguro de Vida", "Seguro Empresarial"])

    with tab1:
        st.subheader("Seguro de Automóvel")
        with st.form("add_seguro_auto_form"):
            placa = st.text_input("Placa")
            modelo = st.text_input("Modelo")
            ano = st.number_input("Ano", min_value=1900, max_value=2025, step=1)
            endereco_id = st.number_input("ID do Endereço (Auto)", min_value=1, step=1)
            submitted = st.form_submit_button("Adicionar Seguro Auto")
            if submitted:
                seguro_data = {"placa": placa, "modelo": modelo, "ano": ano, "endereco_id": endereco_id, "seguro_auto_id": 0}
                try:
                    response = requests.post(f"{API_URL}/seguros/auto/", json=seguro_data)
                    if response.status_code == 200:
                        st.success("Seguro Auto adicionado!")
                    else:
                        st.error(f"Erro: {response.text}")
                except requests.exceptions.RequestException as e:
                    st.error(f"Erro de conexão: {e}")
        
        st.subheader("Seguros Auto Cadastrados")
        try:
            response = requests.get(f"{API_URL}/seguros/auto/")
            if response.status_code == 200:
                data = response.json()
                if data:
                    st.dataframe(pd.DataFrame(data))
                else:
                    st.write("Nenhum seguro auto cadastrado.")
            else:
                st.error("Erro ao buscar seguros auto.")
        except requests.exceptions.RequestException as e:
            st.error(f"Erro de conexão: {e}")

    with tab2:
        st.subheader("Seguro Residencial")
        with st.form("add_seguro_residencial_form"):
            tipo = st.text_input("Tipo de Residência")
            endereco_id = st.number_input("ID do Endereço (Residencial)", min_value=1, step=1)
            submitted = st.form_submit_button("Adicionar Seguro Residencial")
            if submitted:
                seguro_data = {"tipo": tipo, "endereco_id": endereco_id, "seguro_residencial_id": 0}
                try:
                    response = requests.post(f"{API_URL}/seguros/residencial/", json=seguro_data)
                    if response.status_code == 200:
                        st.success("Seguro Residencial adicionado!")
                    else:
                        st.error(f"Erro: {response.text}")
                except requests.exceptions.RequestException as e:
                    st.error(f"Erro de conexão: {e}")

        st.subheader("Seguros Residenciais Cadastrados")
        try:
            response = requests.get(f"{API_URL}/seguros/residencial/")
            if response.status_code == 200:
                data = response.json()
                if data:
                    st.dataframe(pd.DataFrame(data))
                else:
                    st.write("Nenhum seguro residencial cadastrado.")
            else:
                st.error("Erro ao buscar seguros residenciais.")
        except requests.exceptions.RequestException as e:
            st.error(f"Erro de conexão: {e}")

    with tab3:
        st.subheader("Seguro de Vida")
        with st.form("add_seguro_vida_form"):
            atividade = st.text_input("Atividade de Risco")
            endereco_id = st.number_input("ID do Endereço (Vida)", min_value=1, step=1)
            submitted = st.form_submit_button("Adicionar Seguro de Vida")
            if submitted:
                seguro_data = {"atividade": atividade, "endereco_id": endereco_id, "seguro_vida_id": 0}
                try:
                    response = requests.post(f"{API_URL}/seguros/vida/", json=seguro_data)
                    if response.status_code == 200:
                        st.success("Seguro de Vida adicionado!")
                    else:
                        st.error(f"Erro: {response.text}")
                except requests.exceptions.RequestException as e:
                    st.error(f"Erro de conexão: {e}")
        
        st.subheader("Seguros de Vida Cadastrados")
        try:
            response = requests.get(f"{API_URL}/seguros/vida/")
            if response.status_code == 200:
                data = response.json()
                if data:
                    st.dataframe(pd.DataFrame(data))
                else:
                    st.write("Nenhum seguro de vida cadastrado.")
            else:
                st.error("Erro ao buscar seguros de vida.")
        except requests.exceptions.RequestException as e:
            st.error(f"Erro de conexão: {e}")

    with tab4:
        st.subheader("Seguro Empresarial")
        with st.form("add_seguro_empresarial_form"):
            atividade = st.text_input("Atividade da Empresa")
            endereco_id = st.number_input("ID do Endereço (Empresarial)", min_value=1, step=1)
            submitted = st.form_submit_button("Adicionar Seguro Empresarial")
            if submitted:
                seguro_data = {"atividade": atividade, "endereco_id": endereco_id, "seguro_empresarial_id": 0}
                try:
                    response = requests.post(f"{API_URL}/seguros/empresarial/", json=seguro_data)
                    if response.status_code == 200:
                        st.success("Seguro Empresarial adicionado!")
                    else:
                        st.error(f"Erro: {response.text}")
                except requests.exceptions.RequestException as e:
                    st.error(f"Erro de conexão: {e}")

        st.subheader("Seguros Empresariais Cadastrados")
        try:
            response = requests.get(f"{API_URL}/seguros/empresarial/")
            if response.status_code == 200:
                data = response.json()
                if data:
                    st.dataframe(pd.DataFrame(data))
                else:
                    st.write("Nenhum seguro empresarial cadastrado.")
        except requests.exceptions.RequestException as e:
            st.error(f"Erro de conexão: {e}")

elif page == "Propostas":
    st.header("Gerenciar Propostas de Seguro")

    with st.form("add_proposta_form"):
        st.subheader("Adicionar Nova Proposta")
        
        # Organizando os campos em colunas para melhor visualização
        col1, col2, col3 = st.columns(3)
        with col1:
            usuario_id = st.number_input("ID do Usuário", min_value=1, step=1)
            endereco_id = st.number_input("ID do Endereço", min_value=1, step=1)
            corretor_id = st.number_input("ID do Corretor", min_value=1, step=1)
            nome_plano = st.text_input("Nome do Plano")
            valor_parcela = st.number_input("Valor da Parcela", min_value=0.0, format="%.2f")
            num_parcela = st.number_input("Número de Parcelas", min_value=1, step=1)
        
        with col2:
            seguro_auto_id = st.number_input("ID Seguro Auto (Opcional)", min_value=0, step=1)
            seguro_residencial_id = st.number_input("ID Seguro Residencial (Opcional)", min_value=0, step=1)
            seguro_empresarial_id = st.number_input("ID Seguro Empresarial (Opcional)", min_value=0, step=1)
            seguro_vida_id = st.number_input("ID Seguro de Vida (Opcional)", min_value=0, step=1)
            forma_pagamento = st.selectbox("Forma de Pagamento", ["Cartão de Crédito", "Boleto", "Débito Automático"])
            reembolso_franquia_max = st.text_input("Reembolso Máximo da Franquia")

        with col3:
            data_proposta = st.date_input("Data da Proposta")
            vigencia_inicio = st.date_input("Início da Vigência")
            vigencia_fim = st.date_input("Fim da Vigência")
            status_aprovacao = st.checkbox("Aprovada?")
            
        submitted = st.form_submit_button("Adicionar Proposta")

        if submitted:
            proposta_data = {
                "usuario_id": usuario_id, "endereco_id": endereco_id, "seguro_auto_id": seguro_auto_id if seguro_auto_id > 0 else None,
                "seguro_residencial_id": seguro_residencial_id if seguro_residencial_id > 0 else None,
                "seguro_empresarial_id": seguro_empresarial_id if seguro_empresarial_id > 0 else None,
                "seguro_vida_id": seguro_vida_id if seguro_vida_id > 0 else None,
                "corretor_id": corretor_id, "nome_plano": nome_plano, "valor_parcela": valor_parcela, "num_parcela": num_parcela,
                "reembolso_franquia_max": reembolso_franquia_max, "data_proposta": str(data_proposta), "forma_pagamento": forma_pagamento,
                "numero_de_parcelas": num_parcela, "status_aprovacao": status_aprovacao, "numero_apolice": False, 
                "vigencia_inicio": str(vigencia_inicio), "vigencia_fim": str(vigencia_fim),
                "valor_total_pago": 0, "cobertura_limite": 0, "cobertura_premio": 0, "valor_total_liquido": 0, "valor_iof": 0,
                "propostas_seguro_id": 0
            }
            try:
                response = requests.post(f"{API_URL}/propostas_seguro/", json=proposta_data)
                if response.status_code == 200:
                    st.success("Proposta adicionada com sucesso!")
                else:
                    st.error(f"Erro ao adicionar proposta: {response.text}")
            except requests.exceptions.RequestException as e:
                st.error(f"Erro de conexão: {e}")

    st.subheader("Propostas Cadastradas")
    try:
        response = requests.get(f"{API_URL}/propostas_seguro/")
        if response.status_code == 200:
            propostas = response.json()
            if propostas:
                st.dataframe(pd.DataFrame(propostas))
            else:
                st.write("Nenhuma proposta cadastrada.")
        else:
            st.error("Erro ao buscar propostas.")
    except requests.exceptions.RequestException as e:
        st.error(f"Erro de conexão: {e}")

elif page == "Apólices":
    st.header("Gerenciar Apólices")
    with st.form("add_apolice_form"):
        proposta_id = st.number_input("ID da Proposta", min_value=1, step=1)
        submitted = st.form_submit_button("Gerar Apólice")
        if submitted:
            apolice_data = {"proposta_id": proposta_id, "apolice_id": 0}
            try:
                response = requests.post(f"{API_URL}/apolices/", json=apolice_data)
                if response.status_code == 200:
                    st.success("Apólice gerada com sucesso!")
                else:
                    st.error(f"Erro ao gerar apólice: {response.text}")
            except requests.exceptions.RequestException as e:
                st.error(f"Erro de conexão: {e}")

    st.subheader("Apólices Geradas")
    try:
        response = requests.get(f"{API_URL}/apolices/")
        if response.status_code == 200:
            apolices = response.json()
            if apolices:
                st.dataframe(pd.DataFrame(apolices))
            else:
                st.write("Nenhuma apólice gerada.")
        else:
            st.error("Erro ao buscar apólices.")
    except requests.exceptions.RequestException as e:
        st.error(f"Erro de conexão: {e}")

elif page == "Reembolsos":
    st.header("Gerenciar Reembolsos")
    with st.form("add_reembolso_form"):
        seguro_auto_id = st.number_input("ID do Seguro Auto", min_value=1, step=1)
        nome_plano_id = st.number_input("ID do Plano de Seguro", min_value=1, step=1)
        valor = st.number_input("Valor do Reembolso", min_value=0.0, format="%.2f")
        submitted = st.form_submit_button("Solicitar Reembolso")
        if submitted:
            reembolso_data = {"seguro_auto_id": seguro_auto_id, "nome_plano_id": nome_plano_id, "valor": valor, "reembolso_id": 0}
            try:
                response = requests.post(f"{API_URL}/reembolsos/", json=reembolso_data)
                if response.status_code == 200:
                    st.success("Reembolso solicitado com sucesso!")
                else:
                    st.error(f"Erro ao solicitar reembolso: {response.text}")
            except requests.exceptions.RequestException as e:
                st.error(f"Erro de conexão: {e}")

    st.subheader("Reembolsos Solicitados")
    try:
        response = requests.get(f"{API_URL}/reembolsos/")
        if response.status_code == 200:
            reembolsos = response.json()
            if reembolsos:
                st.dataframe(pd.DataFrame(reembolsos))
            else:
                st.write("Nenhum reembolso solicitado.")
        else:
            st.error("Erro ao buscar reembolsos.")
    except requests.exceptions.RequestException as e:
        st.error(f"Erro de conexão: {e}")


