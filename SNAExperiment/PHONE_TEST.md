# Plan for the phone test

The simulator assumes how often phones miss a bundle. This test measures it on real phones. It also shows whether 30 packets every 15 minutes is possible in the background.

**Status.** Set aside by Sam. The paper does not need this test: it states the assumption about offline devices. The plan is kept for when a phone app is built. Nothing is built.

## In short

- **An ordinary iPhone app will probably not manage 15 minutes in the background.** Apple says so itself. Android can probably do it, with the right method. So the test begins by finding the best method for each system, and measures only then.
- **Two stages.** Stage 1: a few phones, all methods, 3 days each. Stage 2: about 20 phones that people use every day, the best method, 14 days, with 15 and 30 minutes side by side.
- **Three numbers count:** the share of bundles missed, the length of the gaps, and the share of days on which a phone sends nothing at all.
- **The length of gaps matters more than was known.** A new check on scratch seeds shows it. See "What the design can bear".
- **The rules that turn the numbers into a decision are fixed here,** before the test.

## Questions

1. Can an app send a bundle every 15 minutes while nobody uses the phone? Every 30?
2. How many bundles does a phone miss, how long are the gaps, and how much do phones differ?
3. On how many days does a phone send nothing?
4. Do phones send more reliably while their owner uses them? The simulator assumes that gaps and photos have nothing to do with each other. If a phone sends mostly while it is in use, then sending says that somebody is using it, and the crowd at that moment is the phones in use.
5. What does it cost in battery and data?

## What the phone systems allow

**iPhone**

| Way | What Apple says |
|---|---|
| Background app refresh | "The system decides the best time to launch your background task" [1]. The forum answer of Apple's own support engineer to regular background work is that it cannot be done [2] |
| Silent push from a server | "the system doesn't guarantee their delivery", and "don't try to send more than two or three per hour" [3]. 15 minutes needs four an hour. 30 minutes needs two |
| Uploads handed to the system in advance | They continue while the app is suspended [4]. A start time can be set for each. It "does not guarantee that the load will begin at the specified date, but only that it will not begin sooner" [5] |
| After the user swipes the app away | No background refresh until the user opens the app again [2] |

**The third way is the one to try hardest.** Filler needs no photo, so a phone can build many bundles in advance and hand them to the system with their start times. When a photo is taken the app is open anyway, and it replaces the next bundle that still waits. How well the system keeps to the start times is not known. The test shows it.

**Android**

| Way | What Android says |
|---|---|
| Periodic work (WorkManager) | At least 15 minutes apart [6]. It does not run while the phone is in Doze, the deep sleep of a phone that lies still [7] |
| Alarms that fire in Doze | At most one every nine minutes [7]. Doze also cuts the network [7] |
| Exemption from battery optimization | Allows the network in Doze [7]. Google Play accepts a direct request only when the core function of the app needs it [7] |
| Rarely used apps | One alarm an hour and no network. In the restricted group one alarm a day [8]. The exemption lifts this [9] |

A study of 625 Android phones found over 50% of the scheduled measurements missing. The same group then reports about 1% with better methods [10]. So the method decides, and stage 1 has to come first.

**Cameras are not affected.** A camera with its own firmware has no such limits. Its gaps come from being switched off or away from a network. This test does not cover them.

## What the design can bear

A new check on scratch seeds (`check_phone.py`). The final design with the delay setting on, 50 linked photos, a week of watching, the passive observer that knows the gaps. The limit is 10%.

| Average gap | Missed bundles | Empty days | 31 phones | 103 phones | 31 phones, those that missed over 10% | 103 phones, the same |
|---|---|---|---|---|---|---|
| 2 hours | 5% | 0.0% | 4.0% [3.3, 4.7] | 1.5% [1.2, 1.9] | 13.0% [9.2, 17.1] | 5.8% [4.4, 7.6] |
| 2 hours | 20% | 0.0% | 4.8% [3.9, 5.7] | 1.7% [1.3, 2.1] | 7.6% [6.1, 9.1] | 2.8% [2.1, 3.5] |
| 2 hours | 37% | 0.0% | 7.0% [5.6, 8.3] | 3.2% [2.6, 3.8] | 8.7% [7.0, 10.5] | 4.1% [3.3, 4.9] |
| 2 hours | 48% | 0.0% | 9.7% [8.3, 11.1] | 4.3% [3.6, 4.8] | 11.3% [9.7, 13.0] | 5.1% [4.3, 5.9] |
| 8 hours | 5% | 0.2% | 6.3% [5.2, 7.3] | 2.6% [2.0, 3.2] | 24.3% [19.0, 29.6] | 12.2% [9.2, 15.7] |
| 8 hours | 20% | 1.1% | 10.3% [8.8, 11.9] | 4.6% [3.7, 5.5] | 16.6% [14.2, 19.3] | 7.7% [6.2, 9.1] |
| 8 hours | 37% | 2.1% | 15.9% [14.1, 17.7] | 7.9% [7.0, 8.9] | 20.9% [18.6, 23.0] | 10.4% [9.1, 11.8] |
| 8 hours | 48% | 3.2% | 19.7% [17.4, 22.1] | 12.9% [11.2, 14.5] | 23.6% [20.9, 26.3] | 15.5% [13.7, 17.3] |

- **With gaps of 2 hours the design bears a lot.** Even when half of all bundles are missed, 103 phones stay at 4.3%.
- **With gaps of 8 hours it bears less.** 8 hours is a night, and one developer reports background refreshes on an iPhone that waited 6 to 12 hours overnight [11]. 31 phones reach the limit when 20% of bundles are missed, and 103 phones pass it when half are missed.
- **A likely reason is the empty day.** The delay setting publishes once in 24 hours. A phone that sent anything in those hours could be the source. A phone that sent nothing could not, and that rules it out. With gaps of 2 hours almost no day is empty. With gaps of 8 hours up to 3% are.
- **So a phone does not have to be perfect.** With the delay setting on, the table points to one main target: that a phone sends something every day. That is much easier than every 15 minutes. Missing fewer bundles still helps.
- **Without the delay setting every gap counts,** because photos publish every 15 minutes.

The first row is the setting of G7, and it gives the same rates: G7 had 3.9% and 1.4%. The check has 32 runs at 31 phones and 16 at 103. It is a guide for this plan and not a result. The gaps of different phones are independent of each other here. Real phones may all be quiet at night, and only the measured logs can show what that does.

## Stage 1: which method works

**Phones.** At least four: two iPhones, a Google Pixel and a Samsung. A Xiaomi or another brand with strict battery rules is a useful fifth.

**Methods.** Each one is its own build of the test app, and runs for 3 days with bundles every 15 minutes.

| Name | System | Method |
|---|---|---|
| I1 | iPhone | Background app refresh |
| I2 | iPhone | Silent push, every 30 minutes and every 15 |
| I3 | iPhone | Uploads handed over in advance with start times, for the next 24 hours. Refilled whenever the app runs |
| I4 | iPhone | I1, I2 and I3 together |
| A1 | Android | Periodic work |
| A2 | Android | Alarms that fire in Doze, with the battery exemption |
| A3 | Android | A service with a permanent notification, with the battery exemption |

**Conditions.** Every method goes through the same three days, written down as they happen:

- Day 1: normal use.
- Day 2: the phone lies still from evening to morning, not charging.
- Day 3: normal use, with the battery saver on.

On an iPhone, one more hour after swiping the app away.

**The choice.** For each system the method with the fewest missed bundles over the three days. If two are within 5 points, the one that needs less from the user.

**Silent push has a price that the test does not show.** It needs a push server that holds a token for every phone, and Apple or Google sees that the phone has the app. If I2 or I4 wins, that is a design decision for Sam, and not only a technical one.

## Stage 2: how often phones miss

**Phones.** 20 phones that people use every day, about half iPhones, with at least three Android brands. More is better. With 10 phones of one system the average is known to about plus or minus 7 points, if phones differ by 10 points from each other.

**Time.** 14 days, so that it holds two weekends.

**15 and 30 minutes on the same phone.** Two builds side by side, one with 15 minutes and one with 30. Both use the method from stage 1. That compares the two in the same pocket, on the same days.

**People do nothing special.** They install it, allow what it asks for, and use the phone as always. They may switch it off, and that counts as a gap.

## What the app sends

- **Real sizes.** One bundle is 30 packets, about 14 kB. A day is 1.33 MB for 15 minutes, and the same for 30 minutes with 60 packets.
- **Three connections,** 10 packets each, to three addresses of one test server. They stand for the first relays.
- **Random bytes only.** No photo, no hash, no credential.
- **The schedule of the design.** A random start for each phone within the interval, then fixed steps.
- **One rule for failures.** If a bundle cannot be sent it is tried again until its window ends. After that it counts as missed. The next bundle is on its own time.

## What is recorded

| What | Why |
|---|---|
| For each bundle: the planned time, start, end, and result | Missed, late and complete |
| What woke the app: the system, a push, an alarm, or the user | Which part of a method does the work |
| Wi-Fi, mobile or none | Gaps of the network against gaps of the system |
| Battery level, charging, battery saver, Doze and app group (Android) | Causes, and the cost |
| When the user opened the app, and restarts | Swiped away, switched off |
| Phone in use or not, at each bundle | Question 4 |
| Phone model, system version, app settings | Differences between brands |

The phone keeps the full log. The server keeps the arrival time and a random number for each phone.

**Optional: the number of photos in each 15 minutes.** It would replace a second assumption of the simulator, how many photos people take and when. It needs access to the photo library. The app would store counts only, and people could say no.

**Privacy.** No name, no location, no content, no network addresses in the server log. Everyone agrees in writing before the start and can have their data deleted. The raw logs are not put in the repository. They show when a person uses their phone.

## Definitions

- **Window.** The design holds each photo for a mark, at 5, 20, 35 and 50 minutes past the hour. A bundle counts for the first mark at least 15 minutes after it was sent. So each mark has a 15-minute window, and a phone that sends on time has one bundle in each.
- **Missed bundle.** No complete bundle in a window. A bundle that arrives late, but still in its window, counts as sent.
- **Missed share.** Missed windows over all windows from the first to the last day. A phone that is switched off or has no network also misses.
- **Gap.** Missed windows in a row.
- **Empty day.** 24 hours, from one daily mark to the next, without a complete bundle.

## The rules for the decision

Fixed before the test. For each rule, the average over the phones of one system.

| Question | Rule |
|---|---|
| **15 or 30 minutes?** | Keep 15 if the missed share is at most 5 points higher than with 30 on the same phones. Otherwise go back to 60 packets every 30 minutes |
| **Does G7 cover real phones?** | Yes, if the missed share is at most 20%, the average gap is at most 2 hours, and phones miss bundles as much while in use as at other times. These are the conditions of G7 |
| **If not covered** | Run the linked cells of G7 again on the measured logs. The limits stay: with the delay setting on, at most 1 in 10 for up to 50 linked photos |
| **Can this system take part?** | If the limit fails on the measured logs, that system needs another method or another schedule before launch |

**Why 5 points.** Without the delay setting, an attacker with 50 linked photos went from 39% to 75% when phones went from 5% to 20% offline (G2, 103 phones). So a few points matter there.

**The measured logs go into the simulator in any case.** They replace the 5% and 20%, and the paper can then report a measured rate.

## If iPhones cannot do it

Ideas in the order to try them. None is tested.

1. **30 minutes for everyone.** Two silent pushes an hour are within what Apple tolerates.
2. **60 minutes for everyone.** G4 tested it for one photo: it passes, and photos wait 110 minutes on average.
3. **Start with cameras and Android.** iPhones join when a method works. Mixed crowds need a test of their own: if iPhones miss far more bundles than the others, the two groups can be told apart, and each hides only among its own.
4. **A network extension, as VPN apps use.** Those run outside the app. Apple's rules for VPN apps apply and may need an organization's account. This has to be checked with Apple first.

**The schedule has to be the same for all phones.** A phone on another schedule stands out.

## What has to be built

| Item | What | Who |
|---|---|---|
| P1 | Test app for Android, with A1 to A3 | I can write it. It installs directly, without a store |
| P2 | Test app for iPhone, with I1 to I4 | I can write the code. Building and installing needs a Mac with Xcode and a paid Apple developer account |
| P3 | Test server: accepts the bundles, stores arrival times, sends the silent pushes | I can write it. Sam hosts it |
| P4 | Analysis: the numbers above for each phone and system, and the rules as code | I can write it, before the test starts |
| P5 | Simulator option: phones follow measured logs in place of the assumed gaps. Off by default | I can write it, with P4 |
| P6 | A page for the people who take part: what the app does, what it records, how to stop | I can draft it |

**Order.** P4 first, tested on invented logs, so that the rules are fixed in code before any data exists. Then P1 and P3, because Android can start without a Mac. Then P2, stage 1, stage 2, P5 and the new runs.

## Open decisions for Sam

| Decision | Recommendation |
|---|---|
| Which phones can take part, and how many | At least 4 for stage 1, 20 for stage 2. With fewer than 10, the test still decides between 15 and 30 minutes. It does not show how much phones differ |
| Mac and Apple developer account | Needed for iPhones. Without them, start with Android |
| Is a push server acceptable in the design? | Test it. Use it only if the uploads handed over in advance do not work |
| Count photos | Yes, as a choice for each person |
| Where the test server runs | A small rented server. Not one of the relays |

## What this test does not show

- **That filler looks like real packets on the wire.** That is the filler test of G3 on captured traffic, and it needs the real app.
- **How cameras behave.**
- **How people behave who do not know that they are in a test.**
- **What a later version of iOS or Android does.** The limits change. The test app should stay in use after launch.

## Sources

Read in December 2026. [2], [10] and [11] were read through a search service only, because the pages did not open. Check them before quoting them.

1. Apple, Choosing Background Strategies for Your App. https://developer.apple.com/documentation/backgroundtasks/choosing-background-strategies-for-your-app
2. Apple Developer Forums, iOS Background Execution Limits, and the threads that refer to it. https://developer.apple.com/forums/thread/685525
3. Apple, Pushing background updates to your App. https://developer.apple.com/documentation/usernotifications/pushing-background-updates-to-your-app
4. Apple, Downloading files in the background. https://developer.apple.com/documentation/foundation/downloading-files-in-the-background
5. Apple, earliestBeginDate. https://developer.apple.com/documentation/foundation/urlsessiontask/earliestbegindate
6. Android, Define work requests. https://developer.android.com/develop/background-work/background-tasks/persistent/getting-started/define-work
7. Android, Optimize for Doze and App Standby. https://developer.android.com/training/monitoring-device-state/doze-standby
8. Android, Power management resource limits. https://developer.android.com/topic/performance/power/power-details
9. Android, App Standby Buckets. https://developer.android.com/topic/performance/appstandby
10. González-Pérez and others, Using mobile devices as scientific measurement instruments: Reliable android task scheduling. Pervasive and Mobile Computing 81, 2022. https://doi.org/10.1016/j.pmcj.2022.101550. The 1% is from a later thesis of the same group.
11. Apple Developer Forums, BGAppRefreshTask remains pending for 6–12 hours overnight in minimal native Swift application. A developer's report, not Apple's. https://developer.apple.com/forums/thread/862563
