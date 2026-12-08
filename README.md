# مكتبة evorl للغة APL

مكتبة evorl للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `evorl`.

## التثبيت

```
عمار مكتبة تحميل evorl
```

أو من داخل مشروعك:

```apl
استورد evorl
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `evorl`، فلازم تكون متسطبة:

```
pip install evorl
```

## الكلمات اللي بتضيفها

**43 عنصراً عربياً** (الدوال: 43، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يفورل_اجينتس_أساس_اجينت` | `evorl.agents.base.Agent` | دالة |
| `يفورل_اجينتس_أساس_اجينت_ترين` | `evorl.agents.base.Agent.train` | دالة |
| `يفورل_اجينتس_أساس_اجينت_حالة_قاموس` | `evorl.agents.base.Agent.state_dict` | دالة |
| `يفورل_اجينتس_أساس_اجينت_حدّث` | `evorl.agents.base.Agent.update` | دالة |
| `يفورل_اجينتس_أساس_اجينت_حمّل` | `evorl.agents.base.Agent.load` | دالة |
| `يفورل_اجينتس_أساس_اجينت_حمّل_حالة_قاموس` | `evorl.agents.base.Agent.load_state_dict` | دالة |
| `يفورل_اجينتس_أساس_اجينت_ساف` | `evorl.agents.base.Agent.save` | دالة |
| `يفورل_اجينتس_أساس_اجينت_سيليكت_اكتيون` | `evorl.agents.base.Agent.select_action` | دالة |
| `يفورل_اجينتس_أساس_اجينت_يفال` | `evorl.agents.base.Agent.eval` | دالة |
| `يفورل_اجينتس_بو_PPO_اجينت` | `evorl.agents.ppo.PPOAgent` | دالة |
| `يفورل_اجينتس_بو_PPO_اجينت_حالة_قاموس` | `evorl.agents.ppo.PPOAgent.state_dict` | دالة |
| `يفورل_اجينتس_بو_PPO_اجينت_حدّث` | `evorl.agents.ppo.PPOAgent.update` | دالة |
| `يفورل_اجينتس_بو_PPO_اجينت_حمّل_حالة_قاموس` | `evorl.agents.ppo.PPOAgent.load_state_dict` | دالة |
| `يفورل_اجينتس_بو_PPO_اجينت_سيليكت_اكتيون` | `evorl.agents.ppo.PPOAgent.select_action` | دالة |
| `يفورل_اجينتس_بو_PPO_نيتورك` | `evorl.agents.ppo.PPONetwork` | دالة |
| `يفورل_اجينتس_بو_PPO_نيتورك_جلب_ديستريبوتيون` | `evorl.agents.ppo.PPONetwork.get_distribution` | دالة |
| `يفورل_اجينتس_بو_PPO_نيتورك_فوروارد` | `evorl.agents.ppo.PPONetwork.forward` | دالة |
| `يفورل_اجينتس_دقن_DQN_اجينت` | `evorl.agents.dqn.DQNAgent` | دالة |
| `يفورل_اجينتس_دقن_DQN_اجينت_حالة_قاموس` | `evorl.agents.dqn.DQNAgent.state_dict` | دالة |
| `يفورل_اجينتس_دقن_DQN_اجينت_حدّث` | `evorl.agents.dqn.DQNAgent.update` | دالة |
| `يفورل_اجينتس_دقن_DQN_اجينت_حمّل_حالة_قاموس` | `evorl.agents.dqn.DQNAgent.load_state_dict` | دالة |
| `يفورل_اجينتس_دقن_DQN_اجينت_سيليكت_اكتيون` | `evorl.agents.dqn.DQNAgent.select_action` | دالة |
| `يفورل_اجينتس_وتيلس_إنشاء_اجينت` | `evorl.agents.utils.create_agent` | دالة |
| `يفورل_اجينتس_وتيلس_حمّل_اجينت` | `evorl.agents.utils.load_agent` | دالة |
| `يفورل_اجينتس_وتيلس_ساف_اجينت` | `evorl.agents.utils.save_agent` | دالة |
| `يفورل_يفولوتيون_بوبولاتيون_بوبولاتيون` | `evorl.evolution.population.Population` | دالة |
| `يفورل_يفولوتيون_بوبولاتيون_بوبولاتيون_ابلي_وبداتيس` | `evorl.evolution.population.Population.apply_updates` | دالة |
| `يفورل_يفولوتيون_بوبولاتيون_بوبولاتيون_حمّل` | `evorl.evolution.population.Population.load` | دالة |
| `يفورل_يفولوتيون_بوبولاتيون_بوبولاتيون_ساف` | `evorl.evolution.population.Population.save` | دالة |
| `يفورل_يفولوتيون_بوبولاتيون_بوبولاتيون_يفالوات` | `evorl.evolution.population.Population.evaluate` | دالة |
| `يفورل_يفولوتيون_ستراتيجيس_CEM` | `evorl.evolution.strategies.CEM` | دالة |
| `يفورل_يفولوتيون_ستراتيجيس_CEM_كومبوت_وبداتيس` | `evorl.evolution.strategies.CEM.compute_updates` | دالة |
| `يفورل_يفولوتيون_ستراتيجيس_NES` | `evorl.evolution.strategies.NES` | دالة |
| `يفورل_يفولوتيون_ستراتيجيس_NES_كومبوت_وبداتيس` | `evorl.evolution.strategies.NES.compute_updates` | دالة |
| `يفورل_يفولوتيون_ستراتيجيس_PGPE` | `evorl.evolution.strategies.PGPE` | دالة |
| `يفورل_يفولوتيون_ستراتيجيس_PGPE_كومبوت_وبداتيس` | `evorl.evolution.strategies.PGPE.compute_updates` | دالة |
| `يفورل_يفولوتيون_ستراتيجيس_يفولوتيون_ستراتيجي` | `evorl.evolution.strategies.EvolutionStrategy` | دالة |
| `يفورل_يفولوتيون_ستراتيجيس_يفولوتيون_ستراتيجي_كومبوت_وبداتيس` | `evorl.evolution.strategies.EvolutionStrategy.compute_updates` | دالة |
| `يفورل_ينفيرونمينتس_ورابيرس_رونينج_متوسط_ستد` | `evorl.environments.wrappers.RunningMeanStd` | دالة |
| `يفورل_ينفيرونمينتس_ورابيرس_رونينج_متوسط_ستد_حدّث` | `evorl.environments.wrappers.RunningMeanStd.update` | دالة |
| `يفورل_ينفيرونمينتس_ورابيرس_نورماليزيد_ينف` | `evorl.environments.wrappers.NormalizedEnv` | دالة |
| `يفورل_ينفيرونمينتس_ورابيرس_نورماليزيد_ينف_ريسيت` | `evorl.environments.wrappers.NormalizedEnv.reset` | دالة |
| `يفورل_ينفيرونمينتس_ورابيرس_نورماليزيد_ينف_ستيب` | `evorl.environments.wrappers.NormalizedEnv.step` | دالة |
