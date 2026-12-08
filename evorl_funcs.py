"""مولّد تلقائياً — مكتبة evorl لـ APL.

مكتبة evorl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية evorl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EVORL_FUNCS = {
    "يفورل_اجينتس_أساس_اجينت": "evorl.agents.base.Agent",
    "يفورل_اجينتس_أساس_اجينت_ترين": "evorl.agents.base.Agent.train",
    "يفورل_اجينتس_أساس_اجينت_حالة_قاموس": "evorl.agents.base.Agent.state_dict",
    "يفورل_اجينتس_أساس_اجينت_حدّث": "evorl.agents.base.Agent.update",
    "يفورل_اجينتس_أساس_اجينت_حمّل": "evorl.agents.base.Agent.load",
    "يفورل_اجينتس_أساس_اجينت_حمّل_حالة_قاموس": "evorl.agents.base.Agent.load_state_dict",
    "يفورل_اجينتس_أساس_اجينت_ساف": "evorl.agents.base.Agent.save",
    "يفورل_اجينتس_أساس_اجينت_سيليكت_اكتيون": "evorl.agents.base.Agent.select_action",
    "يفورل_اجينتس_أساس_اجينت_يفال": "evorl.agents.base.Agent.eval",
    "يفورل_اجينتس_بو_PPO_اجينت": "evorl.agents.ppo.PPOAgent",
    "يفورل_اجينتس_بو_PPO_اجينت_حالة_قاموس": "evorl.agents.ppo.PPOAgent.state_dict",
    "يفورل_اجينتس_بو_PPO_اجينت_حدّث": "evorl.agents.ppo.PPOAgent.update",
    "يفورل_اجينتس_بو_PPO_اجينت_حمّل_حالة_قاموس": "evorl.agents.ppo.PPOAgent.load_state_dict",
    "يفورل_اجينتس_بو_PPO_اجينت_سيليكت_اكتيون": "evorl.agents.ppo.PPOAgent.select_action",
    "يفورل_اجينتس_بو_PPO_نيتورك": "evorl.agents.ppo.PPONetwork",
    "يفورل_اجينتس_بو_PPO_نيتورك_جلب_ديستريبوتيون": "evorl.agents.ppo.PPONetwork.get_distribution",
    "يفورل_اجينتس_بو_PPO_نيتورك_فوروارد": "evorl.agents.ppo.PPONetwork.forward",
    "يفورل_اجينتس_دقن_DQN_اجينت": "evorl.agents.dqn.DQNAgent",
    "يفورل_اجينتس_دقن_DQN_اجينت_حالة_قاموس": "evorl.agents.dqn.DQNAgent.state_dict",
    "يفورل_اجينتس_دقن_DQN_اجينت_حدّث": "evorl.agents.dqn.DQNAgent.update",
    "يفورل_اجينتس_دقن_DQN_اجينت_حمّل_حالة_قاموس": "evorl.agents.dqn.DQNAgent.load_state_dict",
    "يفورل_اجينتس_دقن_DQN_اجينت_سيليكت_اكتيون": "evorl.agents.dqn.DQNAgent.select_action",
    "يفورل_اجينتس_وتيلس_إنشاء_اجينت": "evorl.agents.utils.create_agent",
    "يفورل_اجينتس_وتيلس_حمّل_اجينت": "evorl.agents.utils.load_agent",
    "يفورل_اجينتس_وتيلس_ساف_اجينت": "evorl.agents.utils.save_agent",
    "يفورل_يفولوتيون_بوبولاتيون_بوبولاتيون": "evorl.evolution.population.Population",
    "يفورل_يفولوتيون_بوبولاتيون_بوبولاتيون_ابلي_وبداتيس": "evorl.evolution.population.Population.apply_updates",
    "يفورل_يفولوتيون_بوبولاتيون_بوبولاتيون_حمّل": "evorl.evolution.population.Population.load",
    "يفورل_يفولوتيون_بوبولاتيون_بوبولاتيون_ساف": "evorl.evolution.population.Population.save",
    "يفورل_يفولوتيون_بوبولاتيون_بوبولاتيون_يفالوات": "evorl.evolution.population.Population.evaluate",
    "يفورل_يفولوتيون_ستراتيجيس_CEM": "evorl.evolution.strategies.CEM",
    "يفورل_يفولوتيون_ستراتيجيس_CEM_كومبوت_وبداتيس": "evorl.evolution.strategies.CEM.compute_updates",
    "يفورل_يفولوتيون_ستراتيجيس_NES": "evorl.evolution.strategies.NES",
    "يفورل_يفولوتيون_ستراتيجيس_NES_كومبوت_وبداتيس": "evorl.evolution.strategies.NES.compute_updates",
    "يفورل_يفولوتيون_ستراتيجيس_PGPE": "evorl.evolution.strategies.PGPE",
    "يفورل_يفولوتيون_ستراتيجيس_PGPE_كومبوت_وبداتيس": "evorl.evolution.strategies.PGPE.compute_updates",
    "يفورل_يفولوتيون_ستراتيجيس_يفولوتيون_ستراتيجي": "evorl.evolution.strategies.EvolutionStrategy",
    "يفورل_يفولوتيون_ستراتيجيس_يفولوتيون_ستراتيجي_كومبوت_وبداتيس": "evorl.evolution.strategies.EvolutionStrategy.compute_updates",
    "يفورل_ينفيرونمينتس_ورابيرس_رونينج_متوسط_ستد": "evorl.environments.wrappers.RunningMeanStd",
    "يفورل_ينفيرونمينتس_ورابيرس_رونينج_متوسط_ستد_حدّث": "evorl.environments.wrappers.RunningMeanStd.update",
    "يفورل_ينفيرونمينتس_ورابيرس_نورماليزيد_ينف": "evorl.environments.wrappers.NormalizedEnv",
    "يفورل_ينفيرونمينتس_ورابيرس_نورماليزيد_ينف_ريسيت": "evorl.environments.wrappers.NormalizedEnv.reset",
    "يفورل_ينفيرونمينتس_ورابيرس_نورماليزيد_ينف_ستيب": "evorl.environments.wrappers.NormalizedEnv.step",
}

EVORL_CONSTS = {
}

IMPORT_MODULES = ['evorl', 'evorl.agents.base', 'evorl.agents.dqn', 'evorl.agents.ppo', 'evorl.agents.utils', 'evorl.environments.wrappers', 'evorl.evolution.population', 'evorl.evolution.strategies']
IMPORT_CHECK = r"(?<![\w.])(?:evorl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EVORL_HELP = [
    "# evorl - مكتبة evorl للغة APL",
]

_EVORL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _evorl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EVORL_CONSTS:
        return EVORL_CONSTS[word]
    if word in EVORL_FUNCS:
        return EVORL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EVORL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EVORL_TOKEN.sub(_evorl_replace, text)
