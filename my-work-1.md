# Task 5: SLOs and Burn-Rate Alerts

## Two words in my words

Reliability goal means how many requests must be good. Example play goal 99.9 percent means from 1000 requests, 999 must be good. Only 1 can be bad.

Error budget means how many bad requests we can allow. For play, budget is 0.1 percent. If budget finishes, we should stop new features and fix reliability first.

## Reliability of four weeks

- play: 4339685 requests, 6595 bad, reliability 99.848 percent. Goal 99.9. Not reached.
- search: 2026158 requests, 8457 bad, reliability 99.583 percent. Goal 99.5. Reached.
- download: 722530 requests, 3652 bad, reliability 99.495 percent. Goal 99.5. Not reached, very close.

## Today's alarms

Total alarms 1079 in four weeks. Only 32 times somebody had to act. 354 alarms came at night between 23:00 and 07:00. So most alarms are noise. People switch sound off, this is dangerous.

## Real problems no alarm found

INC-2, INC-4, INC-7 came from listener message. INC-6 found by chance on 25 November. So 4 of 8 problems no alarm found.

## My better rule

Alarm when bad requests in last one hour are more than X percent of total requests in that hour. I check every 5 minutes for play, search and download separately. After one alarm, wait 2 hours before next alarm for same journey, so phone does not ring again and again.

## I tried three values

- X = 1 percent: 23 alarms, found 7 incidents, about 16 false.
- X = 2 percent: 8 alarms, found 6 incidents, about 2 false.
- X = 5 percent: 6 alarms, found 5 incidents, about 1 false.

I choose X = 2 percent. Only 8 alarms in four weeks, compared to 1079 today. It finds INC-1, INC-3, INC-4, INC-5, INC-7, INC-8.

My rule does not find INC-2 (search slow for long time, bad share stayed low) and INC-6 (slow small problem for many days). For these we need a slow burn rate ticket next working day, not night call.

## First steps when my alarm rings

Meaning for listeners: many listeners cannot play, search or download properly now. It is real user problem, not only machine problem.

First three things:
1. Open graph, see which journey is bad and from when.
2. Check last deploy or setting change. If recent change, roll back first.
3. Check server health, disk, database and network. Inform team in group.

## One page for team

Today alarm system rings 1079 times but only 32 times action needed. Night alarms 354. So people do not trust alarm.

My rule rings only 8 times in four weeks and finds 6 of 8 real problems. False alarm about 2. This is about 2 calls per week maximum, as lead wanted.

People can sleep better because alarm means real listener problem. Small slow problems will become ticket for next working day. When budget is finished, we pause new feature and fix reliability first.
