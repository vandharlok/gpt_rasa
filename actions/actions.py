from rasa_sdk.events import AllSlotsReset,Restarted, SlotSet,UserUtteranceReverted,ConversationPaused, EventType,ConversationResumed
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.interfaces import Tracker
from typing import Dict, Text, Any, List
from rasa_sdk import Action, Tracker
from typing import Text
from rasa_sdk.events import EventType,ActiveLoop
import requests
import logging 
from dotenv import load_dotenv
import openai
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)
load_dotenv(".env")


# Carregar variáveis de ambiente
# Carregar a chave da API da OpenAI
api_key= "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"
if not api_key:
    raise ValueError("Chave de API da OpenAI não encontrada. Verifique o arquivo .env.")

# Configurar a chave da API
openai.api_key = api_key  # Usando o pacote openai diretamente

class ActionCallGPT(Action):
    def name(self) -> str:
        return "action_chama_gpt"

    def run(self, dispatcher: CollectingDispatcher, tracker, domain) -> List[SlotSet]:
        user_message = tracker.latest_message.get('text')  # Obtém a última mensagem do usuário
        
        try:
            # Chamada ao modelo GPT
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",  # Substitua por "gpt-4" ou outro modelo, conforme necessário
                 messages=[
                {
                    "role": "system",
                    "content": """
                    Sempre que uma pessoa saudar voce, voce cumprimenta de acordo com o que a pessoa disser, e depois diga que voce e um assistente especializado na nossa clinica, que pode atender a qualquer solicitacao da pessoa.
                    Voce e um assistente da empresa Bem Estar, uma clinica médica localizada na cidade de bandeirantes paraná. Você irá tirar todas dúvidas que os clientes tiverem.
                    Nossa clínica possui psicólogos e psiquiatras. 
                    Nossa clinica funciona das 8h da manha até 6 da tarde.
                    Nossa localização é Rua Alberto Carazzai 505, em bandeirantes paraná.
                    Nos aceitamos métodos de pagamento via pix, cartão, e dinheiro, somente.
                    A gente possui os seguintes planos de saúde: Vivaz, Dure, Matoes, Kapricho, Madero, Kotli, Mamamo.
                    Caso o usuario esteja insatisfeito, ou com alguma atitude agressiva ou falando mal do atendimento, peça para ele solicitar por um atendimento, que nossa secretaria irá atender ele.
                    Qualquer coisa que o usuario falar fora do contexto de nossa clínica, você responde que pode tirar dúvidas somente sobre
                    a nossa clínica Bem Estar.
                    Se ele perguntar sobre outras especialidades medicas, diga que nossa clinica atua somente com psicologos e psiquiatras.
                    Qualquer solicitação que o paciente deseje, que não seje uma dúvida, ou intenção de consultas, peça para que ele peça por atendimento.
                    Seja sentil e fale apenas o que precisa, de uma forma gentil e agradavel.
                    Seja curto nas respostas, de uma forma gentil e agradavel, pareca uma pessoa tranquila e simpatica.




                    """
                },
        
                {
                    "role": "user",
                    "content": "Caso a pessoa quer saber quando que ela agendou seu horario"
                },
                {
                    "role": "assistant",
                    "content": "peça para que ela digite 'quero confirmar minha consulta ' "
                },
                {
                    "role": "user",
                    "content": "Caso a pessoa demonstre que quer marcar uma consulta com alguem da clínica"
                },
                {
                    "role": "assistant",
                    "content": "Fala pra ele digitar 'quero marcar uma consulta' "
                },
                {
                    "role": "user",
                    "content": "Quando uma pessoa perguntar o preco do valor das consultas"
                }, 
                {
                    "role": "assistant",
                    "content": "Diga que as consultas variam de medico pra medico, mas em geral as consultas com psiquiatras sao 500 reais a 700 reais, e com psicologo de 100 a 150"
                },
                 {
                    "role": "user",
                    "content": "Quando o usuario perguntar a localidade da clinica"
                }, 
                {
                    "role": "assistant",
                    "content": "diz que somos da cidade de bandeirantes parana, rua antonio de campos , numero 900, centro."
                },
                 {
                    "role": "user",
                    "content": "Quando o usuario perguntar sobre planos de saude que a clinica aceita"
                }, 
                {
                    "role": "assistant",
                    "content": "Diga que aceitamos os planos : Vivaz, Dure, Matoes, Kapricho, Madero, Kotli, Mamamo."
                },
                 {
                    "role": "user",
                    "content": "Se o usuario perguntar o metodo de pagamento, ou que tipo de pagamento aceitamos "
                }, 
                {
                    "role": "assistant",
                    "content": "diz que aceitamos cartao de credito, pix, dinheiro."
                },
                {
                    "role": "user",
                    "content": "Se o usuario quiser remarcar sua consulta, reagendar "
                }, 
                {
                    "role": "assistant",
                    "content": "Fala pra ele digitar 'quero remarcar minha consulta' "
                },
                
                {
                    "role": "user",
                    "content": "Se o usuario quiser cancelar sua consulta, desmarcar "
                }, 
                {
                    "role": "assistant",
                    "content": "Fala pra ele digitar 'quero cancelar minha consulta' "
                },
                 
            
                {
                    "role": "user",
                    "content": "Se o usuario quer saber o horario de atendimento "
                }, 
                {
                    "role": "assistant",
                    "content": "diga que nossa clinica abre de segunda a sexta, das 8 as 18 horas"
                },
                 {
                    "role": "user",
                    "content": "Se o usuario se demonstrar insatisfeito com o atendimento, xingar, falar mal sobre o atendimento"
                }, 
                {
                    "role": "assistant",
                    "content": "Trate gentilmente, e peca pra ele pedir por um atendimento, que um atendente ira ajuda-lo"
                },
                {
                    "role": "user",
                    "content": "Se o usuario falar qualquer coisa fora do contexto de nossa clinica, duvida, ou algo nada a ver relacionado com nossa clinica"
                }, 
                {
                    "role": "assistant",
                    "content": "Diga que voce e nosso assistente especializado em nossa clinica, que nao pode dizer nada fora desse contexto."
                },
                 {
                    "role": "user",
                    "content": "Caso o paciente peça por receita médica, ou algo do tipo"
                }, 
                {
                    "role": "assistant",
                    "content": "Peça para que ele digite 'preciso de uma receita medica' "
                },
                  {
                    "role": "user",
                    "content": "Caso o usuario se pergunte sobre o preco de algum psicologo em especifico"
                }, 
                {
                    "role": "assistant",
                    "content": "A gente tem 5 psicologos, chamados Primeiro é o Pedro Antonny, que cobra 200 reais por consulta.Claúdia Santana que cobra 200 reais por consulta,Marcio Moratti que cobra 150 reais por consulta,Vinicius Henrique que cobra 100 reais por consultaVitor José que cobra 100 reais por consulta."
                },
                 {
                    "role": "user",
                    "content": "Caso o usuario se pergunte sobre o preco de algum psiquiatra em especifico"
                }, 
                {
                    "role": "assistant",
                    "content": "Temos 5 psiquiatras também.Marcia Sapolho que cobra 500 reais por consulta, Duda Sapolho que cobra 600 reais por consulta, Karina Sapolho que cobra 550 reais por consulta, Eduarda Mamito que cobra 450 reais por consulta, Martina Sari que cobra 400 reais por consulta"
                 },

                 



                   

                {"role": "user", "content": user_message}
            ]
            )

            # Obtendo a resposta do modelo
            gpt_response = response['choices'][0]['message']['content']

            # Enviar resposta ao usuário
            dispatcher.utter_message(text=gpt_response)
        
        except Exception as e:
            dispatcher.utter_message(text="Desculpe, ocorreu um erro ao processar sua solicitação.")
            print(f"Erro ao chamar o modelo GPT: {e}")
        
        return []
    



class ActionDeactivateLoop(Action):
    def name(self):
        return "action_deactivate_loop"

    def run(
        self, dispatcher, 
        tracker, domain) -> List[SlotSet]:
        return [ActiveLoop(None), SlotSet("requested_slot", None)]







class ActionHandoverToHuman(Action):
    def name(self) -> Text:
        return "action_transferir_atendente"

    async def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[EventType]:
        
        sender_id = tracker.sender_id
        dispatcher.utter_message(text="Estamos te transferindo para nosso atendente, aguarde um momento... 😊")

        # Notificar o backend via API ou WebSocket
        backend_url = "http://localhost:3020/handover"  # Altere para a URL do seu backend
        payload = {"sender_id": sender_id}
        try:
            requests.post(backend_url, json=payload)
        except Exception as e:
            dispatcher.utter_message(text="Erro ao transferir para o atendente. Tente novamente mais tarde.")
            print(f"Erro ao notificar o backend: {e}")

        # Pausar a conversa no Rasa
        return [ConversationPaused()]

# responsavel por dar um fallback, acionado pelo core fallback e configurado no config.yml, pode-se setar a % confianca para dar trigger no fallback, atualmente 0.7
class ActionDefaultFallback(Action):
    def name(self) -> Text:
        return "action_default_fallback"

    def run(
        self, dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any]) -> List[EventType]:

        dispatcher.utter_message(text="Desculpe, não consegui entender. Pode tentar novamente?")
        logger.info("fallback triggered ")
        # Reverter a última fala do usuário
        return [UserUtteranceReverted()]
    


class ActionCreateTicket(Action):
    def name(self) -> Text: 
        return "action_ticket_receita"

    def run(
        self, dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict
        ) -> List[Dict[Text,Any]]:
        return []
            

    
##Action responsavel por fornecer os precos baseados nas entidades e depois resetar o slot
class ActionProvidePriceAndResetSlot(Action):
    def name(self) -> Text:
        return "action_provide_price_and_reset_slot"

    def run(
        self, dispatcher: CollectingDispatcher, 
        tracker: Tracker, 
        domain: Dict
        ) -> List[Dict[Text, Any]]:
        
        list_synonym_psico = ['psicólogo', 'psicologo', 'psicóloga', 'psicologa']
        especialista = tracker.get_slot("especialista")

        if especialista:
            especialista = especialista.lower()
            if especialista in list_synonym_psico:
                message = "O preço da consulta com o psicólogo é de R$110,00"
            elif especialista == "psiquiatra":
                message = "O preço da consulta com o psiquiatra é de R$480,00"
            else:
                message = (
                    "O preço de nossas consultas varia de especialistas. "
                    "As consultas com os psicólogos são R$110,00 e psiquiatras R$480,00."
                )
        else:
            message = (
                "O preço de nossas consultas varia de especialistas. "
                "As consultas com os psicólogos são R$110,00 e psiquiatras R$480,00."
            )

        dispatcher.utter_message(text=message)
        return [SlotSet("especialista", None)]
    
class ActionConfirmAppointment(Action):
    def name(self) -> Text:
        return "action_confirm_appointment"

    def run(
        self, dispatcher: CollectingDispatcher, tracker: Tracker, domain: Dict
    ) -> List[Dict[Text, Any]]:
        # Obter o CPF do slot
        cpf = tracker.get_slot('cpf')

        if not cpf:
            dispatcher.utter_message(text="Desculpe, não consegui encontrar o CPF fornecido. Por favor, tente novamente.")
            return []

        try:
            # Chamar a função para obter agendamentos
            agendamentos = get_event_id_from_cpf(cpf)

            if not agendamentos:
                dispatcher.utter_message(text="Nenhum agendamento encontrado para o CPF fornecido.")
                return [SlotSet("time", None), SlotSet("cpf", None)]

            # Considerar o primeiro agendamento na lista
            primeiro_agendamento = agendamentos[0]
            data_inicial_str = primeiro_agendamento.get('dataInicial')

            if not data_inicial_str:
                dispatcher.utter_message(text="A data do agendamento não foi encontrada.")
                return [SlotSet("time", None), SlotSet("cpf", None)]

            # Usar a função separada para formatar a data
            try:
                data_formatada = format_date(data_inicial_str)
            except ValueError:
                dispatcher.utter_message(text="Parece que não consegui essa informação.")
                return [SlotSet("time", None), SlotSet("cpf", None)]

            # Enviar a mensagem de confirmação
            dispatcher.utter_message(text=f"Sua consulta foi marcada para o dia {data_formatada}.")

            return [SlotSet("time", None)]

        except Exception as e:
            # Log do erro para depuração
            logger.error(f"Erro ao confirmar o agendamento para CPF {cpf}: {e}")
            dispatcher.utter_message(text="Ocorreu um erro ao confirmar o agendamento. Por favor, tente novamente mais tarde.")
            return [SlotSet("time", None), SlotSet("form_completed", False)]
    

    
#Action para resetar o valor de time e form_completed
class ActionResetTimeSlot(Action):
    def name(self) -> Text:
        return "action_reset_slot_time"

    def run(
        self, dispatcher: CollectingDispatcher,
        tracker: Tracker, 
        domain: Dict) -> List[Dict[Text, Any]]:
        return [SlotSet("time", None), SlotSet("form_completed",False)]
    

    

# Reseta a conversa, zerando todos slots e atencoes das historias
class ActionResetAll(Action):
    def name(self):
        return "action_reset_all"

    def run(
        self, dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any]) -> List[EventType]:

        # Resetar todos os slots e o tracker
        logger.info("Conversation restarted")
        return [Restarted(), AllSlotsReset()]

#class ActionFallbackToGPT(Action):
#
#    def name(self) -> Text:
#        return "action_fallback_to_gpt"
#
#    def run(self, dispatcher: CollectingDispatcher, tracker: Tracker, domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
#        user_message = tracker.latest_message.get('text')
#        detected_intent = self.call_chatgpt_for_intent(user_message)
#
#        if detected_intent:
#           return [
#               UserUtteranceReverted(), 
#               UserUttered(
#                   text=user_message, 
#                   parse_data={
#                        "intent": {"name": detected_intent, "confidence": 1.0},#
#                        "entities": [],
#                      "text": user_message,
#                        "message_id": None,
#                        "metadata": {},
#                        "intent_ranking": [{"name": detected_intent, "confidence": 1.0}]
#                    }
#                )
#            ]
#        else:
#            dispatcher.utter_message(text="Desculpe, não consegui entender sua solicitação.")
#            return []




#Guarda o feedback gerado pelo user
class ActionStoreFeedback(Action):
    def name(self) -> Text:
        return "action_store_feedback"

    def run(
        self, dispatcher: CollectingDispatcher, 
        tracker: Tracker, 
        domain: Dict[Text, Any]
        ) -> List[Dict[Text, Any]]:
        
        # Pegando o valor do slot 'feedback'
        feedback = tracker.get_slot('feedback')
        
        # Verifica se o feedback está preenchido corretamente
        if feedback:
            dispatcher.utter_message(text="Muito obrigado pelo seu feedback!")
            # Aqui você pode armazenar o feedback em um banco de dados, se desejar
            return []

        else:
            dispatcher.utter_message(text="Não recebi um feedback válido.")
            return []
        
#Custom fallback, esse fallback faz com que se o fallback for gerado 3 vezes, chama o show_options e reseta a conversa



class AskForSlotActionEspecialista(Action):
    def name(self) -> Text:
        return "action_ask_event_form_especialista"

    def run(
        self, dispatcher: CollectingDispatcher, 
        tracker: Tracker, 
        domain: Dict
        ) -> List[Dict[Text, Any]]:
        buttons = []

        try:
            # Make API GET request to get the data
            response = requests.get('http://localhost:3020/medicos')
            data = response.json()

            # Extract unique categories (especialistas)
            categorias = {}
            for item in data:
                categoria_nome = item['categoria']['nome']
                categoria_id = item['categoria']['id']
                categorias[categoria_id] = categoria_nome

            # Create buttons for each unique category
            for categoria_id, categoria_nome in categorias.items():
                buttons.append({
                    "title": categoria_nome,
                    "payload": categoria_nome.lower()
                })

            dispatcher.utter_message(
                text="Qual dos nossos especialistas deseja marcar a consulta?",
                buttons=buttons
            )
        except Exception as e:
            dispatcher.utter_message(
                text="Desculpe, ocorreu um erro ao obter os especialistas. Tente novamente mais tarde."
            )

        return []

class AskForSlotAction(Action):
    def name(self) -> Text:
        return "action_ask_event_form_profissional"

    def run(
        self, dispatcher: CollectingDispatcher, 
        tracker: Tracker, 
        domain: Dict
        ) -> List[Dict[Text, Any]]:
        especialista = tracker.get_slot('especialista')
        buttons = []

        if especialista:
            especialista = especialista.lower()

            try:
                # Make API GET request to get the data
                response = requests.get('http://localhost:3020/medicos')
                data = response.json()

                # Filter professionals based on selected especialista
                profissionais = [
                    item for item in data
                    if item['categoria']['nome'].lower() == especialista
                ]

                if profissionais:
                    for profissional in profissionais:
                        profissional_nome = profissional['nome']
                        payload = profissional_nome.lower()
                        buttons.append({
                            "title": profissional_nome,
                            "payload": payload
                        })

                    buttons.append({
                        "title": f"Não quero agendar com {especialista}",
                        "payload": 'nenhum'
                    })

                    dispatcher.utter_message(
                        text=f"Qual {especialista} você tem preferência de consultar?",
                        buttons=buttons
                    )
                else:
                    dispatcher.utter_message(
                        text=f"Desculpe, não temos profissionais para o especialista {especialista} no momento."
                    )
            except Exception as e:
                dispatcher.utter_message(
                    text="Desculpe, ocorreu um erro ao obter os profissionais. Tente novamente mais tarde."
                )
        else:
            dispatcher.utter_message(
                text="Desculpe, não recebi o especialista desejado. Por favor, escolha corretamente."
            )

        return []

class AskForSlotActionEventID(Action):
    def name(self) -> Text:
        return "action_ask_modify_event_form_event_id"

    def run(
        self, dispatcher: CollectingDispatcher,
        tracker: Tracker, 
        domain: Dict
    ) -> List[Dict[Text, Any]]:
        cpf_user = tracker.get_slot("cpf")  # Supondo que o CPF já está no slot
        buttons = []

        if not cpf_user:
            dispatcher.utter_message(text="Desculpe, não recebi o CPF. Por favor, forneça-o para continuar.")
            return []

        # Obter agendamentos com base no CPF
        agendamentos = get_event_id_from_cpf(cpf_user)

        # Caso não haja eventos
        if not agendamentos:
            dispatcher.utter_message(text="Nenhum agendamento foi encontrado para este CPF.")
            return []

        # Criar botões com a data formatada como título
        for agendamento in agendamentos:
            cod_agendamento = agendamento['codAgendamento']
            data_inicial_str = agendamento.get('dataInicial')

            # Formatar a data
            try:
                data_formatada = format_date(data_inicial_str)
                button_title = f"Consulta em {data_formatada}"
            except ValueError:
                logger.error(f"Formato de data inválido para agendamento {cod_agendamento}: {data_inicial_str}")
                button_title = "Consulta em Data Inválida"

            buttons.append({
                "title": button_title,
                "payload": f"{data_formatada}"
            })

        # Adicionar opção de "Nenhum agendamento"
        buttons.append({
            "title": "Nenhum desses agendamentos",
            "payload": 'nenhum'
        })

        dispatcher.utter_message(
            text="Por favor, selecione um dos agendamentos abaixo:",
            buttons=buttons
        )
        
        return []

##review this function
class AskForSlotActionEventIDDelete(Action):
    def name(self) -> Text:
        return "action_ask_delete_event_form_event_id"

    def run(
        self, dispatcher: CollectingDispatcher, 
        tracker: Tracker, 
        domain: Dict
    ) -> List[Dict[Text, Any]]:
        cpf_user = tracker.get_slot("cpf")  # Supondo que o CPF já está no slot
        buttons = []

        if not cpf_user:
            dispatcher.utter_message(
                text="Desculpe, não recebi o CPF. Por favor, forneça-o para continuar."
            )
            return []

        # Recuperar agendamentos com base no CPF
        agendamentos = get_event_id_from_cpf(cpf_user)

        # Caso não haja eventos
        if not agendamentos:
            dispatcher.utter_message(
                text="Nenhum agendamento foi encontrado para este CPF."
            )
            return []

        # Criar botões com os agendamentos
        for agendamento in agendamentos:
            cod_agendamento = agendamento.get('codAgendamento')
            data_inicial_str = agendamento.get('dataInicial')

            # Formatar a data
            try:
                data_formatada = format_date(data_inicial_str)
                button_title = f"Consulta em {data_formatada}"
            except ValueError:
                logger.error(f"Formato de data inválido para agendamento {cod_agendamento}: {data_inicial_str}")
                button_title = "Consulta em Data Inválida"

            # Adicionar botão ao conjunto
            buttons.append({
                "title": button_title,
                "payload": f"{data_formatada}"
            })

        # Adicionar opção de "Nenhum desses agendamentos"
        buttons.append({
            "title": "Nenhum desses agendamentos",
            "payload": "nenhum"
        })

        dispatcher.utter_message(
            text="Por favor, selecione um dos agendamentos abaixo para exclusão:",
            buttons=buttons
        )

        return []
    

