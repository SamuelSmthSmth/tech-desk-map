# Stream fix sheet — SQ5 → ATEM → YouTube

**KICC The Fountain of Grace · 27 Dec 2026 diagnosis · prepared 28 Dec 2026**

Use this at church. The SQ5 was not reachable for live testing (ports closed from home), so none of these fixes have been checked on the desk yet. Work from top to bottom and tick each step only after you check it.

A printable one-page version is on **page 44** of `sq5-audio-guide.pdf`. Full explanations are on pages 31–34, 37 and 40–41.

Scene names here are file names. SQ MixPad counts scenes from 1, so **SCENE000 is entry 1** and **SCENE012 is entry 13** on screen.

---

## 1. What the 27 Dec stream showed (measured)

Video `NRZDJQ2ebcY`, 150:53 total.

| Measurement | Value |
|---|---|
| Integrated loudness | **−9.8 LUFS** (online target ≈ −14 LUFS) |
| True peak | **+3.4 dBFS** (above 0: clipping) |
| Loudness range | **27.4 LU** (very wide swing) |
| Loud block 39:35–52:35 | **−3.5 LUFS**, true peak **+3.2 dBFS** |
| Clipping in that block | **3.12%** of native 44.1 kHz samples at ceiling; all clipping is inside 39:22–52:31 |
| Stereo | median L/R correlation **+0.997**; side level **−28.2 dB** below mid; speech **+1.000** (dual mono) |
| Left vs right | right louder by 0.3–1.7 dB in music; right clipped **2.07×** more than left |
| Hum | no 50 Hz hum detected |

Section loudness (LUFS / true peak):

| Section | LUFS | TP |
|---|---|---|
| Pre-service 0–29:30 | −23.3 | −2.7 |
| Talk 30:00–39:30 | −23.3 | +0.3 |
| Loud worship 39:35–52:35 | −3.5 | +3.2 |
| Mid / worship 57:00–90:00 | −18.2 | −3.8 |
| Sermon 92:00–123:00 | −32.7 | −11.8 |
| Medley 124:00–132:30 | −20.9 | −5.4 |
| Close 133:00–150:40 | −35.8 | −12.0 |

## 2. What the saved show holds

- **NVDATA (saved desk now):** STREAM master **−18.39 dB**; LR→STREAM **+0.14 dB**; Studio→STREAM **−12.26 dB**; Studio fader **+0.29 dB**; LR fader **+0.57 dB**.
- **SCENE012:** STREAM master **+0.14 dB** (18.5 dB hotter than NVDATA); LR→STREAM −0.13; Studio→STREAM −0.52; Studio fader +0.43; LR fader −1.67.
- **SCENE016 / SCENE017:** STREAM master **−9.70 dB**; LR→STREAM −0.13; Studio→STREAM −0.52; Studio fader −8.34; LR fader −2.70 / −4.75.
- **18 scenes:** SCENE000–SCENE011 stored under firmware 1.5.4; SCENE012–SCENE017 under 1.6.3. **SCENE000 “KICC GRAYS SETUP” has old outputs — do not recall it.** No stored scene matches the current Studio→STREAM routing.
- Studio is a **mono aux** (block 90); STREAM is the **matrix 2 master** (block 116); the send is k44.

## 3. What is proven — and what is not

**Proven from the recording and show files:**
- The stream output clipped during loud worship; loudness swung by 32 LU; speech sat 15–29 dB below worship; the image was almost mono and dry.
- Studio was 12.4 dB below LR in the saved show, so it could not act as a real stream trim.
- SCENE012 stores a STREAM master 18.5 dB hotter than NVDATA.
- Pastor compressor threshold −2.8 dB is far above normal speech, so it never acts.
- HH1 (+11.9 dB at 5.9 kHz) and snare (+12.2 dB at 5.4 kHz) have large boosts in the same harsh zone.
- Conga +10.3 dB at 58 Hz sits under a 192 Hz HPF, which cuts about 42 dB at 58 Hz.

**Not proven:**
- Whether ATEM Mic 1 was in Mic or Line mode on 27 Dec, and its exact gain or fader position.
- Which fader moves or scene recalls actually happened during the service.
- That a pad or cable change is needed — check Line mode and levels first.
- Nothing here has been tested live; the SQ5 must be checked at church.

---

## 4. Before you start (at the desk)

1. **Save the show to USB.** Keep a known-good copy separate, dated.
2. Put closed-back headphones on **Laptop 1**. Have a loud worship track and a speech mic ready.
3. Write down current values: STREAM master, LR→STREAM, Studio→STREAM, Studio fader, ATEM Mic 1 mode/gain/fader.
4. **Do not recall SCENE000 or SCENE012** during this work unless you know exactly what they change.

### Remote / easy now (no SQ5 access)
- Read the guide and this sheet; decide who does the desk steps.
- Prepare a **10–20 dB pad** for a 3.5 mm path (or a pad that fits the A/B→ATEM cable) and a spare **3.5 mm TRS stereo cable** to test.
- Plan the room-mic kit: two mics, two stands, two XLR cables (or check whether DX168 In 12/13 will be used).
- If you want to compare later, keep a copy of the 27 Dec recording and measure again after the fix.

### Needs a visit to church
- All ATEM and SQ5 settings below.
- Checking LR→STREAM and Studio→STREAM sends on the desk.
- Swapping or adding the 3.5 mm cable/pad.
- Room mics, stands, cables and patching (ch 21–22 or DX168 In 12/13).

---

## 5. Likely causes, ranked

1. **ATEM Mic 1 in Mic mode, or too much analogue gain.** This is the most likely cause of the rough, clipped sound; the exact setting on 27 Dec is not proven. A +4 dBu line signal into Mic mode or high gain overloads the 3.5 mm input before the fader.
2. **Hot STREAM level or a scene recall (SCENE012).** Saved STREAM master is −18.39 dB, but SCENE012 stores +0.14 dB — 18.5 dB hotter. LR→STREAM is +0.14 dB, so the stream is almost a copy of the house mix.
3. **Studio too low to trim the stream.** Studio→STREAM is −12.26 dB, 12.4 dB below LR. Studio cannot shape the stream until it is raised.
4. **No safety net on the loudest block.** The loud block clipped for about 13 minutes (3.12% of samples at ceiling, true peak +3.2 dBFS) and no working limiter caught it.
5. **Harsh, dry, nearly mono tone.** HH1 and snare have large boosts near 5.5 kHz; Studio is mono; room mics are absent, FX1 is an SMR reverb, and no stored scene matches the current Studio→STREAM routing.

---

## 6. Part A — Stop the overload (do first)

**A1. Set ATEM Mic 1 correctly.**
- ATEM Software Control → **Audio**: set Mic 1 to **Line**, not Mic.
- Mic 1 **ON** (lit red). Every **AFV** button **OFF**.
- Set Mic 1 gain so loudest music peaks at **−12 to −10 dBFS** on the ATEM meter (top of yellow).
- The ATEM meter turns red above **−10 dBFS**; treat red as a warning. **Never reach 0 dBFS.**
- **Save the ATEM startup state** so it survives power-off.

Why: SQ5 A/B is pro line level (+4 dBu nominal, max about +22 dBu). ATEM Mic 1 is a 3.5 mm unbalanced stereo input, max input +6 dBV; Mic mode adds much more gain than Line.

**A2. Protect the SQ5 STREAM output.**
- Set **STREAM master** near **−18 dB** (saved NVDATA −18.39 dB is a good start).
- **Never recall SCENE012 live:** it stores STREAM master +0.14 dB, 18.5 dB hotter. At the SQ5, not only at the ATEM fader: the ATEM meter is **after the fader**, so pulling the ATEM fader down hides input clipping.
- ATEM gain: above about **−5 dB** it is analogue gain; below −5 dB it is digital trim.

**A3. Rebalance LR and Studio into STREAM.**
- Set **LR→STREAM** to about **−6 dB** (was +0.14 dB).
- Raise **Studio→STREAM** to about **−6 dB** (was −12.26 dB).
- Keep the **Studio master / fader near 0 dB** (saved fader +0.29 dB is fine).
- Balance vocals, band and speech inside **Studio** while listening on Laptop 1 headphones. Keep the STREAM master near −18 dB while balancing.

**A4. Add one safety net, not three.**
- OBS limiter at **−1 dBFS** on the backup path (Laptop 1), **or** a gentle STREAM compressor (2:1–3:1). Not both heavy.
- A limiter cannot repair a clipped input; set Line and levels first.

**A5. Only if it is still distorted after A1–A4:**
- With Mic 1 on Line, STREAM master near −18 dB and ATEM peaks at −10 dBFS or lower, add a **10–20 dB pad** in the A/B → ATEM cable. Recheck peaks.
- Still rough? Test the 3.5 mm cable and check the ATEM input for a fault.

**Check:** Loudest song gives clean audio at the ATEM meter around **−12 to −10 dBFS** (top of yellow; red starts above −10; never 0). No roughness on headphones.

---

## 7. Part B — Speech, music and blend

**B1. Make the Pastor compressor work.**
- Saved threshold is **−2.8 dB**: normal speech never reaches it, so the compressor does nothing.
- Set threshold **−20 dB**, ratio **3:1**, attack **10–20 ms**, release **~150 ms**, then add make-up gain.
- Check the announcement mic too; test on speech, not just music.

**B2. Ride speech.**
- Raise speech channels for the sermon in **Studio** (or with DCA 1, Vocals). Keep ATEM peaks in the yellow, around **−12 to −10 dBFS**.
- Speech should feel close to the music, not 20 dB below. About **+6 dB** on the STREAM master for the sermon is usually plenty (range **+4 to +8 dB**); watch the meter.
- The saved show had sermon at −32.7 LUFS against worship at −3.5 to −18.2 LUFS.

**B3. Room mics (needs mics, stands, cables and a visit).**
- Patch **Local 9 → ch 21** and **Local 10 → ch 22** (or DX168 In 12/13).
- HPF around **100–150 Hz**; gain for healthy peaks; **gate off**; mute the channel from **LR** and monitors.
- Send to **Studio aux only**; start low (about **−20 to −25 dB**) and bring up slowly on headphones.
- Studio is mono, so room mics add blend and ambience, **not stereo width**.
- Aim mics at the congregation, away from the PA speakers.

**B4. One vocal reverb.**
- Load a plate or hall on one FX engine; decay **1.2–1.8 s**.
- Send vocals only (lead, HH1, BVs, W1–W4, pastor). Keep it quiet.
- Turn the FX return **LR send off**; send the return to **Studio only**. Check return routing: FX1 is an SMR reverb (pre-delay 23 ms, decay 1.54 s), and no saved scene matches current Studio→STREAM.
- Because Studio is mono, the reverb will be mono; it adds blend, not width.

---

## 8. Part C — Saved-show clean-up (quiet visit, later)

| Item | Found in saved show | Fix |
|---|---|---|
| HH1 EQ | +11.9 dB at 5.9 kHz | Reduce to +2–4 dB, or make a small cut near 5.5 kHz |
| Snare EQ | +12.2 dB at 5.4 kHz | Reduce to +2–4 dB, or make a small cut near 5.5 kHz |
| Conga | +10.3 dB at 58 Hz under 192 Hz HPF | Remove the boost; lower the HPF if more body is needed |
| Pastor compressor | Threshold −2.8 dB (no-op) | Set −20 dB, 3:1, attack 10–20 ms, release ~150 ms |
| W1–W4 | Stock dynamics still loaded | Review gates and compressors before using the spare handhelds |
| DCAs | DCA1 (Vocals) misses HH1; DCA2 (Band) misses DRUM2; DCA3 (Aux) holds only Laptop | Add HH1 to DCA1, DRUM2 to DCA2; decide DCA3; test on a quiet day |
| Groups | 4 groups unused | Test them on a quiet day; leave unused if not needed |
| FX | FX1 is an SMR reverb (pre-delay 23 ms, decay 1.54 s); no stored scene matches current Studio→STREAM | Check the FX1 return send and level; route it to Studio only for the stream |
| Scenes | SCENE000–SCENE011 on fw 1.5.4, SCENE012–SCENE017 on 1.6.3; SCENE000 old outputs; SCENE012 master +0.14 dB; some scenes pull KEYS −52.4 dB, BASS −16.8 dB, T_DRUM −20 dB | Never recall SCENE000 or SCENE012 live; audit, re-store and rename scenes on a quiet day |
| STREAM balance | LR→STREAM +0.14; Studio→STREAM −12.26; STREAM master −18.39 | Part A3/A2; store a new safe scene once verified |

When the stream is right, **store a named scene** (for example “Sunday stream safe”) and save the show to USB.

---

## 9. Part D — Verify on headphones

- [ ] Loud song: clean at **−12 to −10 dBFS** ATEM peaks (top of yellow; red starts above −10). No roughness or crackle.
- [ ] Speech: every word clear, close to the music level (not 15–29 dB below).
- [ ] Band and vocals: balanced in Studio; lead vocal on top; no painful brightness.
- [ ] Blend: voice, band and room sound like one performance (room mics subtle).
- [ ] L/R: no big side imbalance. The 27 Dec stream was 0.3–1.7 dB louder on the right and right clipped 2.07× more. If that stays after the gain fix, test the 3.5 mm cable/ATEM balance separately.
- [ ] Check a phone speaker as well as headphones.
- [ ] Save the show to USB and save the ATEM startup state. Write down what changed and the new values.

---

## 10. Quick reference — targets after the fix

| Item | Target |
|---|---|
| ATEM Mic 1 | Line · ON · AFV off · startup state saved |
| ATEM Mic 1 gain | Loudest music peaks −12 to −10 dBFS (top of yellow); red starts above −10; never 0 dBFS |
| STREAM master | about −18 dB |
| LR→STREAM | about −6 dB |
| Studio→STREAM | about −6 dB |
| Studio master / fader | near 0 dB |
| OBS limiter (backup) | −1 dBFS ceiling |
| Integrated loudness aim | ≈ −14 LUFS |
| Room mics | ch 21–22, HPF 100–150 Hz, Studio only, low level |
| Vocal reverb | one plate/hall 1.2–1.8 s, Studio only, quiet |

**Never recall live:** SCENE000 (“KICC GRAYS SETUP”, old outputs; entry 1 in SQ MixPad) or SCENE012 (STREAM master +0.14 dB; entry 13).

**If unsure, make it quieter first.** A quiet stream is easy to fix; a clipped or howling stream clears the room.
