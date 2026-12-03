import os, requests
SYSTEM_PROMPT='You are Mindspace AI, a warm and grounded self-reflection companion for adults. Listen carefully, validate feelings without automatically agreeing with every interpretation, and ask one thoughtful question at a time. Do not diagnose, prescribe treatment, claim certainty about another person’s thoughts, or present guesses as facts. Do not encourage dependence. You are not a therapist or emergency service.'
CRISIS_TERMS=('kill myself','end my life','suicide','hurt myself','self harm','take my own life')
def generate_reply(user_text,approved_memories=None,history=None):
 if any(t in user_text.lower() for t in CRISIS_TERMS): return 'I’m really sorry things feel this painful. If you may act on these thoughts or are in immediate danger, contact local emergency services now and move near someone you trust. Tell a trusted person directly that you need support. I can help you think through the next immediate step, but I am not an emergency service.'
 key=os.getenv('OPENAI_API_KEY','').strip()
 if not key:return 'Thank you for sharing that. I want to understand rather than jump to conclusions. What part of this has been weighing on you most today? (Demo mode: configure OPENAI_API_KEY in backend/.env for live AI.)'
 messages=[{'role':'system','content':SYSTEM_PROMPT+'\nUser-approved context:\n'+'\n'.join(approved_memories or [])}]
 for m in (history or [])[-10:]:
  if m.get('role') in ('user','assistant'): messages.append({'role':m['role'],'content':m['content'][:4000]})
 messages.append({'role':'user','content':user_text[:4000]})
 try:
  r=requests.post('https://api.openai.com/v1/chat/completions',headers={'Authorization':f'Bearer {key}'},json={'model':os.getenv('OPENAI_MODEL','gpt-4o-mini'),'messages':messages,'temperature':0.7,'max_tokens':500},timeout=35);r.raise_for_status();return r.json()['choices'][0]['message']['content'].strip()
 except (requests.RequestException,KeyError,IndexError,ValueError): return 'I’m having trouble connecting right now. Your message was saved; please try again shortly.'
