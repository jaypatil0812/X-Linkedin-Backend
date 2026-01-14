import { GoogleGenAI } from "@google/genai";
import { ContentItem, DailyStat } from "../types";

// Initialize Gemini Client
const apiKey = process.env.API_KEY || '';
const ai = new GoogleGenAI({ apiKey });

export const analyzePerformance = async (
  recentContent: ContentItem[], 
  stats: DailyStat[]
): Promise<string> => {
  if (!apiKey) {
    return "API Key is missing. Unable to generate AI insights.";
  }

  try {
    const prompt = `
      You are a senior social media strategist. Analyze the following creator data and provide 3 specific, actionable bullet points to improve performance.
      
      Recent Content:
      ${JSON.stringify(recentContent.slice(0, 5))}
      
      Traffic Trends (Last 3 days):
      ${JSON.stringify(stats.slice(-3))}

      Keep the tone professional yet encouraging. Focus on what topics are working based on the grades.
    `;

    const response = await ai.models.generateContent({
      model: 'gemini-3-flash-preview',
      contents: prompt,
      config: {
        thinkingConfig: { thinkingBudget: 0 } 
      }
    });

    return response.text || "No insights generated.";
  } catch (error) {
    console.error("Error generating insights:", error);
    return "Failed to generate insights. Please try again later.";
  }
};

export const remixHook = async (originalHook: string, analysis: string): Promise<string> => {
    if (!apiKey) return "API Key missing.";
    
    try {
        const prompt = `
            You are a viral content expert. 
            Original Hook: "${originalHook}"
            Why it worked: "${analysis}"
            
            Task: Write 3 variations of this hook for a new topic ("Personal Branding") using the same psychological principles (Negative Curiosity Gap).
            Format: Just the 3 hooks, bulleted.
        `;
        const response = await ai.models.generateContent({
            model: 'gemini-3-flash-preview',
            contents: prompt,
        });
        return response.text || "Could not generate hooks.";
    } catch (e) {
        return "Error generating hooks.";
    }
};

export const generateScript = async (question: string): Promise<string> => {
    if (!apiKey) return "API Key missing.";

    try {
        const prompt = `
            User Question: "${question}"
            
            Task: Write a short, punchy video script (30-60 seconds) answering this question. 
            Structure: Hook (acknowledge question) -> Value (The answer) -> CTA.
        `;
        const response = await ai.models.generateContent({
            model: 'gemini-3-flash-preview',
            contents: prompt,
        });
        return response.text || "Could not generate script.";
    } catch (e) {
        return "Error generating script.";
    }
}