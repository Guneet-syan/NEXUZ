from crewai import Agent, Task, Crew, Process
from integrations.voice_handler import NexuzVoiceIntegrator
from integrations.data_handler import NexuzDataSync

load_dotenv()

# Initialize Integrators
voice_tool = NexuzVoiceIntegrator()
data_tool = NexuzDataSync()

# Define Agents
class NexuzSalesAgents:
    def school_specialist(self):
        return Agent(
            role='School Enrollment Specialist',
            goal='Identify and track school collaborations with data: Name, Join Date, Commitment, Payment.',
            backstory='Robotics education expert who identifies schools ready for collaborative robotics labs.',
            verbose=True
        )

    def voice_specialist(self):
        return Agent(
            role='AI Voice & Outreach Specialist',
            goal='Execute automatic calls via ElevenLabs + Twilio and send WhatsApp follow-ups.',
            backstory='Expert in realistic human-like AI conversations. Uses the NexuzVoiceIntegrator to initiate calls.',
            verbose=True,
            tools=[] # In a real implementation, we would wrap voice_tool.initiate_ai_call as a CrewAI Tool
        )

    def data_sync_agent(self):
        return Agent(
            role='Operations & Data Sync',
            goal='Keep Google Sheets/Excel perfectly synced with all call logs and enrollment data.',
            backstory='Precision-focused agent ensuring zero data loss across sales records. Uses NexuzDataSync.',
            verbose=True
        )

# Define Tasks
class NexuzSalesTasks:
    def school_tracking_task(self, agent):
        return Task(
            description="Audit school enrollment list. Verify name, date, commitment (12/24/36 months), and payment status.",
            agent=agent
        )

    def automatic_call_task(self, agent):
        return Task(
            description="Initiate automatic calls to school principals using ElevenLabs realistic voice. Log if picked, duration, and outcome.",
            agent=agent
        )

    def excel_sync_task(self, agent):
        return Task(
            description="Update the 'Master Sales Sheet' with the latest call records (Name, Number, Status).",
            agent=agent
        )

# Initialize Crew
if __name__ == "__main__":
    agents = NexuzSalesAgents()
    tasks = NexuzSalesTasks()

    sales_crew = Crew(
        agents=[agents.lead_hunter(), agents.the_closer(), agents.data_sync_agent()],
        tasks=[
            tasks.school_tracking_task(agents.lead_hunter()), 
            tasks.automatic_call_task(agents.the_closer()),
            tasks.excel_sync_task(agents.data_sync_agent())
        ],
        process=Process.sequential
    )

    # result = sales_crew.kickoff()
    # print(result)
    print("NEXUZ Sales Agents Initialized.")
