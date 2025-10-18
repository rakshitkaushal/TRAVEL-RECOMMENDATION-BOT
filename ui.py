# ui.py
import gradio as gr
from langchain.memory import ConversationBufferMemory
from weather_agent import WeatherAgent
from analysis_agent import AnalysisAgent
from response_agent import ResponseAgent
from config import SHORT_TERM_MEMORY_LIMIT

# Initialize agents
weather_agent = WeatherAgent()
analysis_agent = AnalysisAgent()
response_agent = ResponseAgent()

# Short-term memory
memory = ConversationBufferMemory(k=SHORT_TERM_MEMORY_LIMIT, memory_key="chat_history")

def travel_recommendation(place, date, preferences):
    """Pipeline: weather → analysis → response"""
    weather_data = weather_agent.get_weather(place, date)
    analysis = analysis_agent.analyze(weather_data, preferences)
    context = f"User plans to visit {place} on {date} and likes {preferences}. Weather: {weather_data}. Analysis: {analysis}."
    reply = response_agent.generate_response(context)
    memory.save_context({"input": context}, {"output": reply})
    return f"🧳 {reply}\n\n📊 Analysis: {analysis['reason']}"

# ---- UI ----
with gr.Blocks(title="🌍 Travel Accommodation Bot") as demo:
    gr.Markdown("# 🌤️ Travel Accommodation Bot\nEnter your details and I’ll tell you if it’s a good idea to visit!")
    place = gr.Textbox(label="🏙️ Place", placeholder="e.g. Manali")
    date = gr.Textbox(label="📅 Date", placeholder="e.g. 2025-12-10")
    preferences = gr.Textbox(label="🎯 What do you like to enjoy?", placeholder="e.g. snow, hiking, beaches")
    btn = gr.Button("Check Recommendation")
    output = gr.Textbox(label="✨ Recommendation", lines=6)
    btn.click(fn=travel_recommendation, inputs=[place, date, preferences], outputs=output)

demo.launch()
