# Process names of Windows games that LockedIn closes during a study session.
#
# Source: arRPC by OpenAsar, file src/process/detectable.json
# https://github.com/OpenAsar/arrpc
# arRPC takes this data from Discord's database of detectable games.
#
# arRPC is licensed under the MIT License, Copyright (c) 2022 OpenAsar.
# A copy of the license is in licenses/arrpc-LICENSE.
#
# The list was filtered and compiled with ChatGPT. It keeps entries with
# game categories and leaves out launchers, generic names such as game.exe
# or javaw.exe, and entries that can only be matched by path or arguments.
#
# 1,509 names, stored in lowercase. Blocking has not been tested for every game.

WINDOWS_PROCESSES = {
    '100orange.exe',  # 100% Orange Juice
    '1914-1918 series.exe',  # Verdun
    '20xx.exe',  # 20XX
    '60seconds.exe',  # 60 Seconds!
    '7daystodie.exe',  # 7 Days to Die
    'aagame.exe',  # America's Army: Proving Grounds
    'absolver-win64-shipping.exe',  # Absolver
    'abzugame-win64-shipping.exe',  # ABZU
    'ac3lhd_32.exe',  # Assassin's Creed Liberation HD
    'ac3mp.exe',  # Assassin's Creed III
    'ac3sp.exe',  # Assassin's Creed III
    'ac4bfmp.exe',  # Assassin's Creed IV Black Flag
    'ac4bfsp.exe',  # Assassin's Creed IV Black Flag
    'acbmp.exe',  # Assassin's Creed Brotherhood
    'acbsp.exe',  # Assassin's Creed Brotherhood
    'acc.exe',  # Assassin's Creed Rogue
    'accgame-win32-shipping.exe',  # Assassin's Creed Chronicles China / Assassin’s Creed® Chronicles: India
    'acclient.exe',  # Asheron's Call
    'aces.exe',  # War Thunder
    'acfc.exe',  # Assassin's Creed Freedom Cry
    'acodyssey.exe',  # Assassin's Creed Odyssey
    'acorigins.exe',  # Assassin's Creed Origins
    'acrsp.exe',  # Assassin's Creed Revelations
    'actionhenk.exe',  # Action Henk
    'acvalhalla.exe',  # Assassin's Creed Valhalla
    'adventure-capitalist.exe',  # AdVenture Capitalist
    'aeon rivals.exe',  # Aeon Rivals
    'aer.exe',  # AER Memories of Old
    'age.exe',  # 神採りアルケミーマイスター
    'age2_x1.exe',  # Age of Empires II: HD Edition
    'age3.exe',  # Age of Empires® III: Complete Collection
    'age3y.exe',  # Age of Empires® III: Complete Collection
    'ageofconan.exe',  # Age of Conan
    'ageofconandx10.exe',  # Age of Conan
    'aim hero.exe',  # Aim Hero
    'aimlab_tb.exe',  # Aim Lab
    'aimtastic.exe',  # Aimtastic
    'airmech.exe',  # AirMech Strike
    'aiwar.exe',  # AI War: Fleet Command
    'alan_wakes_american_nightmare.exe',  # Alan Wake's American Nightmare
    'alanwake.exe',  # Alan Wake
    'albion-online.exe',  # Albion Online
    'alienbreed2assault.exe',  # Alien Breed 2: Assault
    'allegiance.exe',  # Microsoft Allegiance
    'amtrucks.exe',  # American Truck Simulator
    'anarchy.exe',  # Anarchy Online
    'anarchyonline.exe',  # Anarchy Online
    'anno2205.exe',  # Anno 2205
    'anno4.exe',  # ANNO 1404
    'anno5.exe',  # ANNO 2070
    'aoede_s.exe',  # Age of Empires: Definitive Edition
    'aogame.exe',  # Allods Online
    'aok hd.exe',  # Age of Empires II: HD Edition
    'aom_release_final.exe',  # Agents of Mayhem
    'aomx.exe',  # Age of Mythology: Extended Edition
    'aow3.exe',  # Age of Wonders III
    'apb.exe',  # APB Reloaded
    'aq3d.exe',  # AdventureQuest 3D
    'arcania.exe',  # ArcaniA
    'archeage.exe',  # Archeage
    'argentum.exe',  # Argentum Online
    'arizonasunshine.exe',  # Arizona Sunshine
    'arkhamvr.exe',  # Batman: Arkham VR
    'arma2oa_be.exe',  # Arma 2: Operation Arrowhead
    'arma3.exe',  # Arma 3
    'armello.exe',  # Armello
    'armikrog.exe',  # Armikrog
    'armoredwarfare.exe',  # Armored Warfare
    'asamu-win32-shipping.exe',  # A Story About My Uncle
    'ashesescalation_dx11.exe',  # Ashes of the Singularity: Escalation
    'assassinscreed_dx10.exe',  # Assassin's Creed
    'assassinscreediigame.exe',  # Assassin's Creed II
    'assettocorsa.exe',  # Assetto Corsa
    'astebreed.exe',  # Astebreed
    'astro-win64-shipping.exe',  # ASTRONEER
    'astronautsgame-win64-shipping.exe',  # The Vanishing of Ethan Carter
    'atlasgame_be.exe',  # ATLAS
    'attila.exe',  # Total War: ATTILA
    'audiosurf.exe',  # Audiosurf
    'audiosurf2.exe',  # Audiosurf 2
    'avalonlords.exe',  # Avalon Lords: Dawn Rises
    'avgame-win64-shipping.exe',  # Vampyr
    'avp3.exe',  # Aliens vs. Predator
    'avp_dx11.exe',  # Aliens vs. Predator
    'awesomenauts.exe',  # Awesomenauts
    'axiomverge.exe',  # Axiom Verge
    'baba is you.exe',  # Baba Is You
    'badnorth.exe',  # Bad North
    'ballisticoverkill.exe',  # Ballistic Overkill
    'bastion.exe',  # Bastion
    'batim.exe',  # Bendy and the Ink Machine
    'batmanac.exe',  # Batman: Arkham City GOTY
    'batmanak.exe',  # Batman: Arkham Knight
    'batmanorigins.exe',  # Batman: Arkham Origins
    'battalion.exe',  # BATTALION 1944
    'battleblocktheater.exe',  # BattleBlock Theater
    'battlechefbrigade.exe',  # Battle Chef Brigade
    'battlefront.exe',  # STAR WARS™ Battlefront™ (classic)
    'battlefrontii.exe',  # Star Wars: Battlefront 2 (Classic, 2005)
    'battlegrounds.exe',  # STAR WARS™ Galactic Battlegrounds Saga
    'battlegrounds_cc.exe',  # STAR WARS™ Galactic Battlegrounds Saga
    'battlegrounds_x1.exe',  # STAR WARS™ Galactic Battlegrounds Saga
    'battlegrounds_x2.exe',  # STAR WARS™ Galactic Battlegrounds Saga
    'battlerite.exe',  # Battlerite
    'battleriteroyale.exe',  # Battlerite Royale
    'battleroyaletrainer-win64-shipping.exe',  # Battle Royale Trainer
    'battles-win.exe',  # Bloons TD Battles
    'battletech.exe',  # BATTLETECH
    'battleworldskronos.exe',  # Battle Worlds: Kronos
    'bayonetta.exe',  # Bayonetta
    'bbcse.exe',  # BlazBlue: Continuum Shift Extend
    'bbtag.exe',  # BlazBlue Cross Tag Battle
    'beamng.drive.exe',  # BeamNG.drive
    'beamng.drive.x64.exe',  # BeamNG.drive
    'beat saber.exe',  # Beat Saber
    'beathazard.exe',  # Beat Hazard
    'beginnersguide.exe',  # The Beginner's Guide
    'besiege.exe',  # Besiege
    'bf1.exe',  # Battlefield 1
    'bf2.exe',  # Battlefield 2
    'bf2142.exe',  # Battlefield 2142
    'bf3.exe',  # Battlefield 3
    'bf4.exe',  # Battlefield 4
    'bf4cte.exe',  # Battlefield 4
    'bfbc2game.exe',  # Battlefield: Bad Company 2
    'bfh.exe',  # Battlefield™ Hardline
    'bge.exe',  # Beyond Good and Evil
    'bgt.exe',  # Bloody Good Time
    'bh6.exe',  # Resident Evil 6 / Biohazard 6
    'bhd.exe',  # Resident Evil / biohazard HD REMASTER
    'bia.exe',  # Brothers in Arms: Road to Hill 30
    'binding_of_isaac.exe',  # The Binding of Isaac
    'bio4.exe',  # resident evil 4 / biohazard 4
    'bioshock.exe',  # BioShock™ Remastered
    'bioshock2.exe',  # BioShock 2
    'bioshock2hd.exe',  # BioShock™ 2 Remastered
    'bioshockhd.exe',  # BioShock™ Remastered
    'bioshockinfinite.exe',  # BioShock Infinite
    'bit heroes.exe',  # Bit Heroes
    'blackdesert32.exe',  # Black Desert Online
    'blackdesert64.exe',  # Black Desert Online
    'blackguards 2.exe',  # Blackguards 2
    'blackguards.exe',  # Blackguards
    'blacklist_dx11_game.exe',  # Tom Clancy's Splinter Cell Blacklist
    'blackmirror.exe',  # Black Mirror
    'blackops.exe',  # Call of Duty: Black Ops
    'blackops4.exe',  # Call of Duty Black Ops 4
    'blackopscoldwar.exe',  # Call of Duty®: Black Ops Cold War
    'blackopsmp.exe',  # Call of Duty: Black Ops
    'blackshot.exe',  # BlackShot: Mercenary Warfare FPS
    'blacksurvival.exe',  # Black Survival
    'blackwake.exe',  # Blackwake
    'blockland.exe',  # Blockland
    'blocknload.exe',  # Block N Load
    'blockpost.exe',  # BLOCKPOST
    'blocksport.exe',  # Block Sport
    'bloodbowl2_dx_32.exe',  # Blood Bowl 2
    'bloodlinechampions.exe',  # Bloodline Champions
    'bloodstainedrotn-win64-shipping.exe',  # Bloodstained: Ritual of the Night
    'bloody trapland.exe',  # Bloody Trapland
    'bloonstd6.exe',  # Bloons TD 6
    'boid.exe',  # Boid
    'bombercrew.exe',  # Bomber Crew
    'borderlands2.exe',  # Borderlands 2
    'borderlands3.exe',  # Borderlands 3
    'borderlandspresequel.exe',  # Borderlands: The Pre-Sequel
    'boundless.exe',  # Boundless
    'bout2.exe',  # The Book of Unwritten Tales 2
    'bpsr.exe',  # Blue Protocol: Star Resonance
    'braid.exe',  # Braid
    'brawlhalla.exe',  # Brawlhalla
    'breach.exe',  # Into the Breach
    'bridge_constructor_portal.exe',  # Bridge Constructor Portal
    'bridge_constructor_stunts.exe',  # Bridge Constructor Stunts
    'bridgeconstructor.exe',  # Bridge Constructor
    'bridgeconstructorplayground.exe',  # Bridge Constructor Playground
    'broforce_beta.exe',  # Broforce
    'brokenage.exe',  # Broken Age
    'brokeprotocol.exe',  # BROKE PROTOCOL: Online City RPG
    'brothers.exe',  # Brothers - A Tale of Two Sons
    'brutallegend.exe',  # Brutal Legend
    'btd5-win.exe',  # Bloons TD5
    'btdadventuretime.exe',  # Bloons Adventure Time TD
    'burnoutparadise.exe',  # Burnout Paradise: The Ultimate Box
    'cabal.exe',  # CABAL Online
    'cabalmain.exe',  # CABAL Online
    'caggame-win64-shipping.exe',  # GRAV
    'caggameserver.exe',  # GRAV
    'call_to_arms.exe',  # Call to Arms
    'callofcthulhu.exe',  # Call of Cthulhu
    'cardhunter.exe',  # Card Hunter
    'cargocommander.exe',  # Cargo Commander
    'carrier.exe',  # Carrier Command: Gaea Mission
    'castleminerz.exe',  # CastleMiner Z
    'cataclysm-tiles.exe',  # Cataclysm: Dark Days Ahead
    'celeste.exe',  # Celeste
    'chaosrebornwin64.exe',  # Chaos Reborn
    'childoflight.exe',  # Child of Light
    'chronicle.exe',  # Chronicle: RuneScape Legends
    'chronicon.exe',  # Chronicon
    'cities in motion.exe',  # Cities in Motion
    'cities.exe',  # Cities: Skylines
    'civilization4.exe',  # Sid Meier's Civilization® IV Complete
    'civilizationbe_dx11.exe',  # Sid Meier's Civilization: Beyond Earth
    'civilizationbe_mantle.exe',  # Sid Meier's Civilization: Beyond Earth
    'civilizationv_dx11.exe',  # Sid Meier's Civilization V
    'civilizationvi.exe',  # Sid Meier's Civilization VI
    'ck2game.exe',  # Crusader Kings II
    'client_tos.exe',  # Tree of Savior (English Ver.)
    'clone drone in the danger zone.exe',  # Clone Drone in the Danger Zone
    'clonk.exe',  # Clonk Rage
    'cloudbuilt.exe',  # Cloudbuilt
    'cloudsandsheep2.exe',  # Clouds & Sheep 2
    'clragexe.exe',  # Ragnarok Online
    'clustertruck.exe',  # Clustertruck
    'cm black sea.exe',  # Combat Mission Black Sea
    'cm3.exe',  # Crazy Machines 3
    'cms2015.exe',  # Car Mechanic Simulator 2015
    'cmw.exe',  # Chivalry: Medieval Warfare
    'cnc3ep1.exe',  # Command and Conquer 3: Kane's Wrath
    'cod.exe',  # Call of Duty® Black Ops 7
    'cod25-cod.exe',  # Call of Duty® Black Ops 7
    'cod2mp_s.exe',  # Call of Duty 2
    'cod2sp_s.exe',  # Call of Duty 2
    'codwaw.exe',  # Call of Duty: World at War
    'codwawmp.exe',  # Call of Duty: World at War
    'cof.exe',  # Cry of Fear
    'coj.exe',  # Call of Juarez
    'coj_dx10.exe',  # Call of Juarez
    'cojbibgame_x86.exe',  # Call of Juarez: Bound in Blood
    'com.supercell.clashroyale.exe',  # Clash Royale
    'combatarms.exe',  # Combat Arms
    'comedy night.exe',  # Comedy Night
    'conansandbox.exe',  # Conan Exiles
    'conansandbox_be.exe',  # Conan Exiles
    'contagion.exe',  # Contagion
    'control_dx11.exe',  # Control
    'control_dx12.exe',  # Control
    'cortex command.exe',  # Cortex Command
    'crabchampions-win64-shipping.exe',  # Crab Champions
    'crashbandicootnsanetrilogy.exe',  # Crash Bandicoot™ N. Sane Trilogy
    'crawl.exe',  # Crawl
    'creativerse.exe',  # Creativerse
    'crimsonland.exe',  # Crimsonland
    'critterchronicles.exe',  # The Book of Unwritten Tales: The Critter Chronicles
    'crosscode-beta.exe',  # CrossCode
    'crossfire.exe',  # CrossFire
    'crossout-d3d9.exe',  # Crossout
    'crossout.exe',  # Crossout
    'crowfallclient.exe',  # Crowfall
    'crusader2.exe',  # Stronghold Crusader 2
    'crushcrush.exe',  # Crush Crush
    'cryptark.exe',  # CRYPTARK
    'crysis.exe',  # Crysis
    'crysis2.exe',  # Crysis 2
    'crysis3.exe',  # Crysis 3
    'crysis64.exe',  # Crysis
    'cs2d.exe',  # CS2D
    'csd2.exe',  # Cook, Serve, Delicious! 2!!
    'csdgogbuild.exe',  # Cook, Serve, Delicious!
    'csdsteambuild.exe',  # Cook, Serve, Delicious!
    'csgo.exe',  # Counter-Strike: Global Offensive
    'cuphead.exe',  # Cuphead
    'cw3.exe',  # Creeper World 3: Arc Eternal
    'cyberpunk2077.exe',  # Cyberpunk 2077
    'dandara.exe',  # Dandara
    'danganronpa.exe',  # Danganronpa: Trigger Happy Havoc
    'daorigins.exe',  # Dragon Age: Origins / Dragon Age: Origins - Ultimate Edition
    'darkest hour.exe',  # Darkest Hour: A Hearts of Iron Game
    'darkest houren.exe',  # Darkest Hour: A Hearts of Iron Game
    'darkest hourkr.exe',  # Darkest Hour: A Hearts of Iron Game
    'darkest.exe',  # Darkest Dungeon
    'darkfall.exe',  # Rise of Agon
    'darkfall_roa.exe',  # Rise of Agon
    'darknessii.exe',  # The Darkness II
    'darksiders1.exe',  # Darksiders Warmastered Edition
    'darksiders2.exe',  # Darksiders II: Deathinitive Edition
    'darksiders3.exe',  # Darksiders III
    'darksiderspc.exe',  # Darksiders Warmastered Edition
    'darksouls.exe',  # DARK SOULS™: REMASTERED
    'darksoulsii.exe',  # DARK SOULS II: Scholar of the First Sin / DARK SOULS™ II
    'darksoulsiii.exe',  # DARK SOULS III
    'darksoulsremastered.exe',  # DARK SOULS™: REMASTERED
    'darkstarone.exe',  # DarkStar One
    'darkwood.exe',  # Darkwood
    'darwin.exe',  # Darwin Project
    'dauntless-win64-shipping.exe',  # Dauntless
    'dawnofman.exe',  # Dawn of Man
    'dayofinfamy.exe',  # Day of Infamy
    'dayofinfamy_be.exe',  # Day of Infamy
    'dayz.exe',  # DayZ
    'dayz_x64.exe',  # DayZ
    'dbxv.exe',  # DRAGON BALL XENOVERSE
    'dbxv2.exe',  # DRAGON BALL XENOVERSE 2
    'dcgame.exe',  # DC Universe Online
    'dcs.exe',  # DCS World
    'ddda.exe',  # Dragon's Dogma: Dark Arisen
    'ddo.exe',  # Dragon's Dogma Online
    'dead space.exe',  # Dead Space™
    'deadage.exe',  # Dead Age
    'deadbydaylight-egs-shipping.exe',  # Dead by Daylight
    'deadbydaylight-win64-shipping.exe',  # Dead by Daylight
    'deadcells.exe',  # Dead Cells
    'deadcore.exe',  # DeadCore
    'deadfrontier2.exe',  # Dead Frontier 2
    'deadislandgame.exe',  # Dead Island Definitive Edition
    'deadislandgame_x86_rwdi.exe',  # Dead Island Riptide Definitive Edition
    'deadislandriptidegame.exe',  # Dead Island Riptide Definitive Edition
    'deadly30.exe',  # Deadly 30
    'deadmaze.exe',  # Dead Maze
    'deadrising2.exe',  # Dead Rising 2
    'deadrising3.exe',  # Dead Rising 3
    'deadspace2.exe',  # Dead Space 2
    'deblob.exe',  # de Blob
    'deblob2.exe',  # de Blob 2
    'deceit.exe',  # Deceit
    'deep space waifu.exe',  # DEEP SPACE WAIFU
    'defensegrid2_release.exe',  # Defense Grid 2
    'deltaforceclient.exe',  # Delta Force
    'democracy3.exe',  # Democracy 3
    'deponia.exe',  # Deponia / Deponia: The Complete Journey
    'depressionquest.exe',  # Depression Quest
    'depthgame.exe',  # Depth
    'descenders.exe',  # Descenders
    'desertsofkharak32.exe',  # Homeworld: Deserts of Kharak
    'desertsofkharak64.exe',  # Homeworld: Deserts of Kharak
    'destiny2.exe',  # Destiny 2
    'deusex.exe',  # Deus Ex: Game of the Year Edition
    'devilian.exe',  # Devilian
    'devilmaycry4_dx10.exe',  # Devil May Cry® 4 Special Edition
    'devilmaycry4_dx9.exe',  # Devil May Cry® 4 Special Edition
    'devilmaycry4specialedition.exe',  # Devil May Cry® 4 Special Edition
    'devimaycry4.exe',  # Devil May Cry® 4 Special Edition
    'dfo.exe',  # Dungeon Fighter Online
    'dftfd.exe',  # Delta Force: Task Force Dagger
    'diablo ii.exe',  # Diablo II
    'diablo iii.exe',  # Diablo III
    'diablo iii64.exe',  # Diablo III
    'diablo.exe',  # Diablo
    'diadraempty.exe',  # Diadra Empty
    'diadraempty154lw.exe',  # Diadra Empty
    'diadraempty154plus.exe',  # Diadra Empty
    'dinodday.exe',  # Dino D-Day
    'dinohordegame.exe',  # ORION: Prelude
    'dirt2_game.exe',  # DiRT 2
    'dirt3_game.exe',  # DiRT 3
    'dirt4.exe',  # DiRT 4
    'discipl2.exe',  # Disciples II: Gallean's Return
    'disciple.exe',  # Disciples Sacred Lands Gold
    'disco dodgeball.exe',  # Robot Roller-Derby Disco Dodgeball
    'dishonored.exe',  # Dishonored
    'dishonored2.exe',  # Dishonored 2
    'disneyinfinity2.exe',  # Disney Infinity 2.0: Gold Edition
    'disneyinfinity3.exe',  # Disney Infinity 3.0: Gold Edition
    'distance.exe',  # Distance
    'dmc-devilmaycry.exe',  # DmC Devil May Cry
    'dndclient.exe',  # Dungeons & Dragons Online®
    'dndclient64.exe',  # Dungeons & Dragons Online®
    'dofus.exe',  # Dofus
    'dolphin.exe',  # Dolphin
    'domina.exe',  # Domina
    'dontstarve.exe',  # Don't Starve
    'dontstarve_steam.exe',  # Don't Starve
    'doom3.exe',  # DOOM 3
    'doomx64.exe',  # DOOM
    'doorkickers.exe',  # Door Kickers
    'dota2.exe',  # Dota 2
    'doubledragon.exe',  # Double Dragon Neon
    'dow2.exe',  # Warhammer 40,000: Dawn of War II - Retribution
    'downwell.exe',  # Downwell
    'dqxgame.exe',  # ドラゴンクエストＸ　いにしえの竜の伝承　オンライン
    'dr2_us.exe',  # Danganronpa 2: Goodbye Despair
    'dragonage2.exe',  # Dragon Age II
    'dragonageinquisition.exe',  # Dragon Age™: Inquisition
    'dragonfall.exe',  # Shadowrun: Dragonfall - Director's Cut
    'dragonfinsoup.exe',  # Dragon Fin Soup
    'dragonnest.exe',  # Dragon Nest
    'dreamfall chapters.exe',  # Dreamfall Chapters: The Longest Journey
    'drt.exe',  # DiRT Rally
    'ds.exe',  # DEATH STRANDING
    'dubdash.exe',  # Dub Dash
    'duckgame.exe',  # Duck Game
    'dukeforever.exe',  # Duke Nukem Forever
    'dundefgame.exe',  # Dungeon Defenders
    'dungeoneering.exe',  # Guild of Dungeoneering
    'dungeonland.exe',  # Dungeonland
    'dungeonoftheendless.exe',  # Dungeon of the Endless
    'dungeons2.exe',  # Dungeons 2
    'dungreed.exe',  # Dungreed
    'dustaet.exe',  # Dust: An Elysian Tail
    'dustforce.exe',  # Dustforce
    'dwarf fortress.exe',  # Dwarf Fortress
    'dwarves.exe',  # The Dwarves
    'dxhr.exe',  # Deus Ex: Human Revolution - Director's Cut
    'dxhrdc.exe',  # Deus Ex: Human Revolution - Director's Cut
    'dxmd.exe',  # Deus Ex: Mankind Divided™
    'dyinglightgame.exe',  # Dying Light
    'ed6_win.exe',  # The Legend of Heroes: Trails in the Sky
    'ed6_win2.exe',  # The Legend of Heroes: Trails in the Sky SC
    'ed6_win2_dx9.exe',  # The Legend of Heroes: Trails in the Sky SC
    'ed6_win_dx9.exe',  # The Legend of Heroes: Trails in the Sky
    'edf41.exe',  # EARTH DEFENSE FORCE 4.1  The Shadow of New Despair
    'edna.exe',  # Edna & Harvey: The Breakout
    'elex.exe',  # ELEX
    'elitedangerous.exe',  # Elite Dangerous
    'elitedangerous32.exe',  # Elite Dangerous
    'elitedangerous64.exe',  # Elite Dangerous
    'elsword.exe',  # Elsword
    'emily is away.exe',  # Emily is Away
    'empire.exe',  # Total War: EMPIRE – Definitive Edition
    'empires2.exe',  # Age of Empires II: HD Edition
    'endfield.exe',  # Arknights:Endfield
    'endlesslegend.exe',  # Endless Legend
    'endlessspace2.exe',  # Endless Space 2
    'entropia.exe',  # Entropia Universe
    'eqclient.exe',  # EverQuest
    'eqgame.exe',  # EverQuest
    'escapedeadisland.exe',  # Escape Dead Island
    'escapefromtarkov.exe',  # Escape from Tarkov
    'escapefromtarkovarena.exe',  # Escape from Tarkov: Arena
    'ethancarter-win64-shipping.exe',  # The Vanishing of Ethan Carter Redux
    'eu3.exe',  # Europa Universalis III
    'eu3game.exe',  # Europa Universalis III
    'eu4.exe',  # Europa Universalis IV
    'europa1400gold.exe',  # The Guild Gold Edition
    'europa1400gold_tl.exe',  # The Guild Gold Edition
    'eurotrucks.exe',  # Euro Truck Simulator
    'eurotrucks2.exe',  # Euro Truck Simulator 2
    'everlasting summer.exe',  # Everlasting Summer
    'everquest2.exe',  # EverQuest II
    'evilwithin.exe',  # The Evil Within
    'evoland2.exe',  # Evoland 2
    'evolve.exe',  # Evolve / Evolve Stage 2
    'exefile.exe',  # EVE Online
    'expendabros.exe',  # The Expendabros
    'eye.exe',  # E.Y.E: Divine Cybermancy
    'f.e.a.r. 3.exe',  # F.E.A.R. 3
    'f1_2015.exe',  # F1 2015
    'f1_2017.exe',  # F1 2017
    'f1_2018.exe',  # F1 2018
    'fable anniversary.exe',  # Fable Anniversary
    'factorio.exe',  # Factorio
    'factorygame-win64-shipping.exe',  # Satisfactory
    'factorygameegs-win64-shipping.exe',  # Satisfactory
    'factorygamesteam-win64-shipping.exe',  # Satisfactory
    'faeria.exe',  # Faeria
    'fallout2.exe',  # Fallout 2
    'fallout2hr.exe',  # Fallout 2
    'fallout3.exe',  # Fallout 3: Game of the Year Edition
    'fallout4.exe',  # Fallout 4
    'fallout4vr.exe',  # Fallout 4 VR
    'fallout76.exe',  # Fallout 76
    'falloutnv.exe',  # Fallout: New Vegas
    'falloutshelter.exe',  # Fallout Shelter
    'falloutw.exe',  # Fallout
    'farcry2.exe',  # Far Cry 2
    'farcry3.exe',  # Far Cry® 3
    'farcry3_d3d11.exe',  # Far Cry® 3
    'farcry4.exe',  # FarCry 4
    'farcry5.exe',  # Far Cry 5
    'farcrynewdawn.exe',  # Far Cry New Dawn
    'farmingsimulator2015game.exe',  # Farming Simulator 15
    'farmingsimulator2017game.exe',  # Farming Simulator 17
    'farmtogether.exe',  # Farm Together
    'fc3_blooddragon_d3d11_b.exe',  # Far Cry 3 Blood Dragon
    'fcprimal.exe',  # Far Cry Primal
    'fear2.exe',  # F.E.A.R. 2: Project Origin
    'fenris-win64-shipping.exe',  # Fortified
    'fez.exe',  # FEZ
    'ff3_win32.exe',  # Final Fantasy III
    'ff7_en.exe',  # FINAL FANTASY VII
    'ff8_en.exe',  # FINAL FANTASY VIII
    'ff8_es.exe',  # FINAL FANTASY VIII
    'ff8_fr.exe',  # FINAL FANTASY VIII
    'ffx.exe',  # FINAL FANTASY X/X-2 HD Remaster
    'ffxiii2.exe',  # FINAL FANTASY XIII-2
    'ffxiii2img.exe',  # FINAL FANTASY XIII-2
    'ffxiiiimg.exe',  # FINAL FANTASY XIII
    'ffxiv.exe',  # FINAL FANTASY XIV Online
    'ffxiv_dx11.exe',  # FINAL FANTASY XIV Online
    'ffxv_s.exe',  # FINAL FANTASY XV WINDOWS EDITION
    'fifa15.exe',  # FIFA 15
    'fifa18.exe',  # FIFA 18
    'firewatch.exe',  # Firewatch
    'fivenightsatfreddys.exe',  # Five Nights at Freddy's
    'fivenightsatfreddys2.exe',  # Five Nights at Freddy's 2
    'flamebreak.exe',  # Flamebreak
    'flatout2.exe',  # FlatOut 2
    'flightsimulator.exe',  # Microsoft Flight Simulator
    'forgettabledungeon.exe',  # The Forgettable Dungeon
    'forhonor.exe',  # For Honor
    'fortify.exe',  # FORTIFY
    'fortniteclient-win64-shipping.exe',  # Fortnite
    'forts.exe',  # Forts
    'forza_x64_release_final.exe',  # Forza Horizon 3
    'forzahorizon4.exe',  # Forza Horizon 4
    'forzahorizon5.exe',  # Forza Horizon 5
    'foxgame-win32-shipping.exe',  # Blacklight: Retribution
    'fractured space.exe',  # Fractured Space
    'fragpunk.exe',  # FragPunk
    'fran bow.exe',  # Fran Bow
    'freeman guerrilla warfare.exe',  # Freeman: Guerrilla Warfare
    'freestyle2.exe',  # FreeStyle 2: Street Basketball
    'from_dust.exe',  # From Dust
    'from_the_depths.exe',  # From The Depths
    'frostpunk.exe',  # Frostpunk
    'fsd-win64-shipping.exe',  # Deep Rock Galactic
    'fsw2.exe',  # Full Spectrum Warrior: Ten Hammers
    'ftk.exe',  # For The King
    'ftlgame.exe',  # FTL: Faster Than Light
    'furcadia.exe',  # Furcadia
    'furi.exe',  # Furi
    'fuse.exe',  # Fuse
    'future soldier dx11.exe',  # Tom Clancy's Ghost Recon Future Soldier
    'future soldier.exe',  # Tom Clancy's Ghost Recon Future Soldier
    'gamemd.exe',  # Command & Conquer™ Red Alert 2 and Yuri’s Revenge
    'gang beasts.exe',  # Gang Beasts
    'garfield_master7.exe',  # Garfield Kart
    'garfieldkartnomulti.exe',  # Garfield Kart
    'gc2twilightofthearnor.exe',  # Galactic Civilizations II: Ultimate Edition
    'gcst.exe',  # Groove Coaster
    'ge.exe',  # Granado Espada
    'ge2rb.exe',  # GOD EATER 2 Rage Burst
    'geargame.exe',  # Gears of War 4
    'gears5.exe',  # Gears 5
    'generals.exe',  # Command & Conquer™: Generals and Zero Hour
    'genitaljousting.exe',  # Genital Jousting
    'genshinimpact.exe',  # Genshin Impact
    'geometrydash.exe',  # Geometry Dash
    'ggxxacpr_win.exe',  # GUILTY GEAR XX ACCENT CORE PLUS R
    'gh3.exe',  # Guitar Hero III: Legends of Rock
    'ghostrecon.exe',  # Tom Clancy's Ghost Recon
    'ghwt.exe',  # Guitar Hero World Tour
    'glimpsegame.exe',  # We Happy Few
    'gn_enbu.exe',  # Touhou Puppet Dance Performance
    'goatgame-win32-shipping.exe',  # Goat Simulator
    'goldrushthegame.exe',  # Gold Rush: The Game
    'golf with your friends.exe',  # Golf With Your Friends
    'golfit-win64-shipping.exe',  # Golf It!
    'gonner.exe',  # GoNNER
    'goog.exe',  # Grey Goo
    'gorn.exe',  # GORN
    'gourmelee.exe',  # GourMelee
    'grandchase.exe',  # GrandChase
    'grandia2.exe',  # Grandia II Anniversary Edition
    'graveyard keeper.exe',  # Graveyard Keeper
    'grb.exe',  # Ghost Recon Breakpoint
    'grb_upp.exe',  # Ghost Recon Breakpoint
    'grb_vulkan.exe',  # Ghost Recon Breakpoint
    'grid2.exe',  # GRID 2
    'grid2_avx.exe',  # GRID 2
    'gridautosport_avx.exe',  # GRID Autosport
    'grim dawn.exe',  # Grim Dawn
    'grisaia.exe',  # The Fruit of Grisaia
    'grotesque tactics.exe',  # Grotesque Tactics: Evil Heroes
    'growhome.exe',  # Grow Home
    'grw.exe',  # Tom Clancy's Ghost Recon Wildlands
    'gta--vc.exe',  # Grand Theft Auto: Vice City
    'gta-sa.exe',  # Grand Theft Auto San Andreas
    'gta-vc.exe',  # Grand Theft Auto: Vice City
    'gta3.exe',  # Grand Theft Auto III
    'gta_sa.exe',  # Grand Theft Auto San Andreas
    'gtaiv.exe',  # Grand Theft Auto IV
    'gtanki online.exe',  # Tanki Online
    'guild3.exe',  # The Guild 3
    'guildii.exe',  # The Guild 2 Renaissance / The Guild II
    'guiltygearxrd.exe',  # GUILTY GEAR Xrd -REVELATOR-
    'gunpoint.exe',  # Gunpoint
    'guns up.exe',  # GUNS UP!
    'gunsnboxes.exe',  # Guns N' Boxes
    'gunsoficarusonline.exe',  # Guns of Icarus Alliance / Guns of Icarus Online
    'gurrah-win64-shipping.exe',  # Swords of Gurrah
    'gurrah.exe',  # Swords of Gurrah
    'gw.exe',  # Guild Wars
    'gw2-64.exe',  # Guild Wars 2
    'gw2.exe',  # Guild Wars 2
    'gw2.main_win64_retail.exe',  # Plants vs Zombies GW2
    'gwent.exe',  # GWENT: The Witcher Card Game
    'h3vr.exe',  # Hot Dogs, Horseshoes & Hand Grenades
    'h5_game.exe',  # Might and Magic - Heroes V
    'hacknet.exe',  # Hacknet
    'hades.exe',  # Hades
    'halfdead.exe',  # Half dead
    'halo.exe',  # Halo: Combat Evolved
    'haloce.exe',  # Halo Custom Edition
    'hammerwatch.exe',  # Hammerwatch
    'hand of fate.exe',  # Hand of Fate
    'hand simulator.exe',  # Hand Simulator
    'hate plus.exe',  # Hate Plus
    'hatintimegame.exe',  # A Hat in Time
    'hatoful.exe',  # Hatoful Boyfriend
    'hawkengame-win32-shipping.exe',  # HAWKEN
    'hawkengame-win64-shipping.exe',  # HAWKEN
    'hearthstone.exe',  # Hearthstone
    'heat_signature.exe',  # Heat Signature
    'heavyweapon.exe',  # Heavy Weapon Deluxe
    'hedra.exe',  # Project Hedra
    'hellbladegame-win64-shipping.exe',  # Hellblade
    'hellbound-win64-shipping.exe',  # Hellbound: Survival Mode
    'helldivers.exe',  # HELLDIVERS™
    'hellion.exe',  # Hellion
    'hero_siege.exe',  # Hero Siege
    'heroblocks.exe',  # Block Sport
    'heroes of the storm.exe',  # Heroes of the Storm
    'heroesandgeneralsdesktop.exe',  # Heroes & Generals WWII
    'heroesofthestorm.exe',  # Heroes of the Storm
    'heroesofthestorm_x64.exe',  # Heroes of the Storm
    'hex.exe',  # HEX: Shards of Fate
    'hidden folks.exe',  # Hidden Folks
    'hideandshriek-win64-shipping.exe',  # Hide and Shriek
    'highguardclient-win64-shipping.exe',  # Highguard
    'hindie.exe',  # Houdini Indie
    'hindie.steam.exe',  # Houdini Indie
    'hitmanbloodmoney.exe',  # Hitman: Blood Money
    'hl.exe',  # Half-Life
    'hl2p.exe',  # Portal
    'hma.exe',  # Hitman: Absolution
    'hng.exe',  # Heroes & Generals WWII
    'hob.exe',  # Hob
    'hoi2.exe',  # Hearts of Iron II
    'hoi3.exe',  # Hearts of Iron III
    'hoi3_tfh.exe',  # Hearts of Iron III
    'hoi3_tfh_kor.exe',  # Hearts of Iron III
    'hoi3game.exe',  # Hearts of Iron III
    'hoi4.exe',  # Hearts of Iron IV
    'hollow_knight.exe',  # Hollow Knight
    'holodrive.exe',  # Holodrive
    'homefront.exe',  # Homefront / Homefront: The Revolution
    'homm3 2.0.exe',  # Heroes of Might and Magic III HD
    'hon.exe',  # Heroes of Newerth
    'hotlava.exe',  # Hot Lava
    'hotlinemiami.exe',  # Hotline Miami
    'hotlinemiami2.exe',  # Hotline Miami 2: Wrong Number
    'houseflipper.exe',  # House Flipper
    'houseparty.exe',  # House Party
    'howtosurvive.exe',  # How to Survive
    'howtosurvive2.exe',  # How to Survive 2
    'human.exe',  # Human: Fall Flat
    'hungerdungeon.exe',  # Hunger Dungeon
    'huniecamstudio.exe',  # HunieCam Studio
    'huniepop.exe',  # HuniePop
    'hunt.exe',  # Hunt: Showdown (Test Server)
    'hurtworld.exe',  # Hurtworld
    'hurtworldclient.exe',  # Hurtworld
    'hwr.exe',  # Heroes of Hammerwatch
    'hyperlightdrifter.exe',  # Hyper Light Drifter
    'hyperuniverse.exe',  # Hyper Universe
    'hytaleclient.exe',  # Hytale
    'iambread.exe',  # I am Bread
    'ibbobb.exe',  # ibb & obb
    'idledragons.exe',  # Idle Champions of the Forgotten Realms
    'il-2.exe',  # IL-2 Sturmovik: Battle of Stalingrad
    'indeath-win64-shipping.exe',  # In Death
    'indiana jones and the fate of atlantis.exe',  # Indiana Jones® and the Fate of Atlantis™
    'indianaepicgamestore-win64-shipping.exe',  # The Outer Worlds
    'infantry.exe',  # Infantry
    'injustice2.exe',  # Injustice™ 2
    'insulam-win64-shipping.exe',  # Estranged: The Departure
    'insurgency.exe',  # Insurgency
    'insurgency_be.exe',  # Insurgency
    'insurgencyclient-win64-shipping.exe',  # Insurgency: Sandstorm
    'invisibleinc.exe',  # Invisible, Inc.
    'ionbranch.exe',  # Islands of Nyne: Battle Royale
    'ionbranch_be.exe',  # Islands of Nyne: Battle Royale
    'iracingsim.exe',  # iRacing
    'iracingsim64.exe',  # iRacing
    'ironsnout.exe',  # Iron Snout
    'isaac-ng.exe',  # The Binding of Isaac: Rebirth
    'isaac.exe',  # The Binding of Isaac
    'iw3mp.exe',  # Call of Duty 4: Modern Warfare
    'iw3sp.exe',  # Call of Duty 4: Modern Warfare
    'iw4mp.exe',  # Call of Duty: Modern Warfare 2
    'iw4sp.exe',  # Call of Duty: Modern Warfare 2
    'iw5mp.exe',  # Call of Duty: Modern Warfare 3
    'iw5sp.exe',  # Call of Duty: Modern Warfare 3
    'iw7_ship.exe',  # Call of Duty: Infinite Warfare
    'jadeempire.exe',  # Jade Empire: Special Edition
    'jalopy.exe',  # Jalopy
    'jamp.exe',  # STAR WARS™ Jedi Knight: Jedi Academy™
    'jasp.exe',  # STAR WARS™ Jedi Knight: Jedi Academy™
    'jd2017.exe',  # Just Dance 2017
    'jediacademy.exe',  # STAR WARS™ Jedi Knight: Jedi Academy™
    'joar.exe',  # Journey of a Roach
    'jobsimulator.exe',  # Job Simulator
    'joshua.exe',  # SuperPower 2
    'jotun.exe',  # Jotun
    'jurassicpark100.exe',  # Jurassic Park: The Game
    'justcause.exe',  # Just Cause
    'justcause2.exe',  # Just Cause 2
    'justcause3.exe',  # Just Cause 3
    'justfishing.exe',  # Just Fishing
    'jwe.exe',  # Jurassic World Evolution
    'kag.exe',  # King Arthur's Gold
    'kfgame.exe',  # Killing Floor 2
    'killer queen black.exe',  # Killer Queen Black
    'kingdom.exe',  # Kingdom: Classic
    'kingdomsandcastles.exe',  # Kingdoms and Castles
    'kingmaker.exe',  # Pathfinder: Kingmaker
    'kingoffighters2002um.exe',  # THE KING OF FIGHTERS 2002 UNLIMITED MATCH
    'kingofmeat-release.exe',  # King of Meat
    'kofxiii.exe',  # King of Fighters XIII
    'kopp2.exe',  # Knights of Pen and Paper 2
    'kritika_client.exe',  # Kritika Online
    'ksp.exe',  # Kerbal Space Program
    'ksp_x64.exe',  # Kerbal Space Program
    'ktane.exe',  # Keep Talking and Nobody Explodes
    'l2.exe',  # Lineage II
    'landmark64.exe',  # Landmark
    'lanoire.exe',  # L.A. Noire
    'lastdayofjune.exe',  # Last Day of June
    'lastyear-win64-shippinggame.exe',  # Last Year: The Nightmare
    'lawbreakers.exe',  # LawBreakers
    'lcgol.exe',  # Lara Croft and the Guardian of Light
    'league of legends.exe',  # League of Legends
    'learn to fly 3.exe',  # Learn to Fly 3
    'left4dead.exe',  # Left 4 Dead
    'legendofdungeon.exe',  # Legend of Dungeon
    'legion td 2.exe',  # Legion TD 2
    'lego_worlds_dx11.exe',  # LEGO® Worlds
    'legobatman.exe',  # LEGO Batman
    'legohobbit.exe',  # LEGO® The Hobbit™
    'legojurassicworld_dx11.exe',  # LEGO® Jurassic World
    'legomarvelavengers.exe',  # LEGO® MARVEL's Avengers
    'legomarvelavengers_dx11.exe',  # LEGO® MARVEL's Avengers
    'legostarwarssaga.exe',  # LEGO® Star Wars™: The Complete Saga
    'legoswtfa_dx11.exe',  # LEGO® STAR WARS™: The Force Awakens
    'lethalleague.exe',  # Lethal League
    'letthemcome.exe',  # Let Them Come
    'life is strange - before the storm.exe',  # Life is Strange: Before the Storm
    'limbo.exe',  # LIMBO
    'lineage.exe',  # Lineage
    'lineageii.exe',  # Lineage II
    'lisa.exe',  # LISA
    'littlenightmares.exe',  # Little Nightmares
    'lms.exe',  # Last Man Standing
    'loadout.exe',  # Loadout
    'loki-win64-shipping.exe',  # SUPERVIVE
    'loki.exe',  # SUPERVIVE
    'long live santa.exe',  # Long Live Santa!
    'longlivethequeen.exe',  # Long Live The Queen
    'looterkings.exe',  # Looterkings
    'lordsofthefallen.exe',  # Lords Of The Fallen
    'lost_castle.exe',  # Lost Castle
    'losthorizon2.exe',  # Lost Horizon 2
    'lostsaga.exe',  # Lost Saga North America
    'lotdgame.exe',  # Deadlight: Director's Cut
    'lotroclient.exe',  # The Lord of the Rings Online™
    'lovelyplanet.exe',  # Lovely Planet
    'loversinadangerousspacetime.exe',  # Lovers in a Dangerous Spacetime
    'lrff13.exe',  # LIGHTNING RETURNS: FINAL FANTASY XIII
    'lsgame_be.exe',  # Line of Sight
    'lumini_win64.exe',  # Lumini
    'm1-win64-shipping.exe',  # The First Descendant
    'mabinogi.exe',  # Mabinogi
    'madmachines.exe',  # MAD MACHINES
    'madmax.exe',  # Mad Max
    'mafia2.exe',  # Mafia II
    'mafia3.exe',  # Mafia III
    'magicduels.exe',  # Magic Duels
    'magicite.exe',  # Magicite
    'magicka.exe',  # Magicka
    'magicka2.exe',  # Magicka 2
    'majestyhd.exe',  # Majesty Gold HD
    'maniaplanet.exe',  # ManiaPlanet
    'maplestory.exe',  # MapleStory
    'maplestory2.exe',  # MapleStory 2
    'marssteam.exe',  # Surviving Mars
    'marvelheroes2016.exe',  # Marvel Heroes 2016
    'marvelheroesomega.exe',  # Marvel Heroes 2016
    'masseffect2.exe',  # Mass Effect™ 2
    'masseffect3.exe',  # Mass Effect™ 3
    'masseffectandromeda.exe',  # Mass Effect™: Andromeda
    'massive.exe',  # Massive
    'masterreboot.exe',  # Master Reboot
    'masters of anima.exe',  # Masters of Anima
    'maxpayne3.exe',  # Max Payne 3
    'mb_wfas.exe',  # Mount & Blade: With Fire and Sword
    'mbaa.exe',  # MELTY BLOOD Actress Again Current Code
    'mcc-win64-shipping.exe',  # Halo: The Master Chief Collection
    'mechwarrioronline.exe',  # MechWarrior Online
    'medieval2.exe',  # Medieval II: Total War
    'medievalengineers.exe',  # Medieval Engineers
    'memoria.exe',  # Memoria
    'menofvalor.exe',  # Men of Valor
    'meridian - new world.exe',  # Meridian: New World
    'metal gear rising revengeance.exe',  # METAL GEAR RISING: REVENGEANCE
    'meteor60seconds.exe',  # Meteor 60 Seconds!
    'metro2033.exe',  # Metro 2033 Redux
    'metroconflict.exe',  # Metro Conflict: The Origin
    'metroll.exe',  # Metro: Last Light Redux
    'metronomicon.exe',  # The Metronomicon: Slay The Dance Floor
    'mgs2_sse.exe',  # Metal Gear Solid 2 Substance
    'mgsgroundzeroes.exe',  # METAL GEAR SOLID V: GROUND ZEROES
    'mgsvmgo.exe',  # METAL GEAR SOLID V: THE PHANTOM PAIN
    'mgsvtpp.exe',  # METAL GEAR SOLID V: THE PHANTOM PAIN
    'mgv.exe',  # METAL GEAR SURVIVE
    'midair-win64-test.exe',  # Midair
    'might & magic heroes vi.exe',  # Might & Magic Heroes VI
    'minecraft.windows.exe',  # Minecraft
    'minimetro.exe',  # Mini Metro
    'minionmasters.exe',  # Minion Masters
    'mirrorsedge.exe',  # Mirror's Edge
    'mirrorsedgecatalyst.exe',  # Mirror's Edge™ Catalyst
    'miscreated.exe',  # Miscreated
    'mise.exe',  # The Secret of Monkey Island™ Special Edition
    'misec.exe',  # The Secret of Monkey Island™ Special Edition
    'mistsurv-win64-shipping.exe',  # Mist Survival
    'mitosis.exe',  # Mitos.is: The Game
    'mk10.exe',  # Mortal Kombat X
    'mkke.exe',  # Mortal Kombat Komplete Edition
    'mmh7game-win64-shipping.exe',  # Might & Magic Heroes VII
    'mn9game.exe',  # Mighty No. 9
    'mobiusff.exe',  # MOBIUS FINAL FANTASY
    'moderncombatversus.exe',  # Modern Combat Versus
    'momodorarutm.exe',  # Momodora: Reverie Under the Moonlight
    'monaco.exe',  # Monaco
    'monkey2.exe',  # Monkey Island™ 2 Special Edition: LeChuck's Revenge™
    'monkeyisland101.exe',  # Tales of Monkey Island
    'monkeyisland102.exe',  # Tales of Monkey Island
    'monkeyisland103.exe',  # Tales of Monkey Island
    'monkeyisland104.exe',  # Tales of Monkey Island
    'monkeyisland105.exe',  # Tales of Monkey Island
    'monsterhunterworld.exe',  # MONSTER HUNTER: WORLD
    'monsterprom.exe',  # Monster Prom
    'moonbasealphagame.exe',  # Moonbase Alpha
    'moonhunters.exe',  # Moon Hunters
    'moonlighter.exe',  # Moonlighter
    'mordhau-win64-shipping.exe',  # MORDHAU
    'morrowind.exe',  # The Elder Scrolls III: Morrowind
    'mountain.exe',  # Mountain
    'mountyourfriends.exe',  # Mount Your Friends
    'mow_assault_squad.exe',  # Men of War: Assault Squad
    'mow_assault_squad_ed.exe',  # Men of War: Assault Squad
    'mow_assualt_squad.exe',  # Men of War: Assault Squad
    'mowas2.exe',  # Men of War: Assault Squad 2
    'mowas_2.exe',  # Men of War: Assault Squad 2
    'mro-win64-shipping.exe',  # Magic Realm: Online
    'mtga.exe',  # MTGArena
    'mudrunner.exe',  # Spintires: MudRunner
    'mugensouls.exe',  # Mugen Souls
    'mulegend.exe',  # MU Legend
    'munin.exe',  # Munin
    'murderouspursuits.exe',  # Murderous Pursuits
    'mwoclient.exe',  # MechWarrior Online
    'mysummercar.exe',  # My Summer Car
    'napoleon.exe',  # Napoleon: Total War
    'nba2k17.exe',  # NBA 2K17
    'nba2k19.exe',  # NBA 2K19
    'necrodancer.exe',  # Crypt of the NecroDancer
    'necropolis.exe',  # Necropolis
    'nekojishi.exe',  # Nekojishi
    'nekopara_vol0.exe',  # NEKOPARA Vol. 0
    'nekopara_vol1.exe',  # NEKOPARA Vol. 1
    'neocronclient.exe',  # Neocron Evolution
    'neoscavenger.exe',  # NEO Scavenger
    'neptuniarebirth1.exe',  # Hyperdimension Neptunia Re;Birth1
    'neptuniarebirth2.exe',  # Hyperdimension Neptunia Re;Birth2 Sisters Generation
    'neptuniarebirth3.exe',  # Hyperdimension Neptunia Re;Birth3 V Generation
    'never split the party.exe',  # Never Split the Party
    'neverwinter.exe',  # Neverwinter
    'newcolossus_x64vk.exe',  # Wolfenstein II: The New Colossus
    'newworld.exe',  # New World
    'nfs11.exe',  # Need for Speed: Hot Pursuit
    'nfs13.exe',  # Need for Speed™ Most Wanted
    'nfs16.exe',  # Need for Speed™
    'nfsc.exe',  # Need for Speed: Carbon
    'nidhogg.exe',  # Nidhogg
    'nierautomata.exe',  # NieR:Automata
    'night in the woods.exe',  # Night in the Woods
    'nino2.exe',  # Ni no Kuni™ II: Revenant Kingdom
    'nioh.exe',  # Nioh: Complete Edition
    'nitronicrush.exe',  # Nitronic Rush
    'nms.exe',  # No Man's Sky
    'nnt.exe',  # Oddworld: New 'n' Tasty
    'northgard.exe',  # Northgard
    'nosgoth.exe',  # Nosgoth
    'ns2.exe',  # Natural Selection 2
    'ns3fb.exe',  # NARUTO SHIPPUDEN: Ultimate Ninja STORM 3 Full Burst
    'nsuns3.exe',  # NARUTO SHIPPUDEN: Ultimate Ninja STORM 3 Full Burst
    'nsuns4.exe',  # NARUTO SHIPPUDEN: Ultimate Ninja STORM 4
    'nsunsr.exe',  # NARUTO SHIPPUDEN: Ultimate Ninja STORM Revolution
    'nuclearthrone.exe',  # Nuclear Throne
    'obduction-win64-shipping.exe',  # Obduction
    'oblivion.exe',  # The Elder Scrolls IV: Oblivion
    'offworld.exe',  # Offworld Trading Company
    'ogat.exe',  # Of Guards And Thieves
    'okami.exe',  # OKAMI HD / 大神 絶景版
    'olliolli2.exe',  # OlliOlli2: Welcome to Olliwood
    'omensight.exe',  # Omensight
    'one finger death punch.exe',  # One Finger Death Punch
    'oneshot.exe',  # OneShot
    'onraid.exe',  # ONRAID
    'onward.exe',  # Onward
    'openrct2.exe',  # RollerCoaster Tycoon 2: Triple Thrill Pack
    'oppw3.exe',  # ONE PIECE PIRATE WARRIORS 3
    'organtrail.exe',  # Organ Trail: Director's Cut
    'ori.exe',  # Ori and the Blind Forest: Definitive Edition
    'oride.exe',  # Ori and the Blind Forest: Definitive Edition
    'orwell.exe',  # Orwell
    'osbuddy.exe',  # RuneScape
    'osbuddy64.exe',  # RuneScape
    'osirisnewdawn.exe',  # Osiris: New Dawn
    'osu!.exe',  # osu!
    'otherlandsclient-win64-shipping.exe',  # Rend
    'outlast2.exe',  # Outlast 2
    'outriders-win64-shipping.exe',  # OUTRIDERS
    'overcooked.exe',  # Overcooked
    'overcooked2.exe',  # Overcooked! 2
    'overgrowth.exe',  # Overgrowth
    'overwatch.exe',  # Overwatch
    'owlboy.exe',  # Owlboy
    'oxygennotincluded.exe',  # Oxygen Not Included
    'pa.exe',  # Planetary Annihilation: TITANS
    'painkiller.exe',  # Painkiller: Black Edition
    'paintball war.exe',  # Paintball War
    'paintthetownred.exe',  # Paint the Town Red
    'paladins.exe',  # Paladins
    'paladinseac.exe',  # Paladins
    'papersplease.exe',  # Papers, Please
    'passpartout.exe',  # Passpartout: The Starving Artist
    'pavlov-win64-shipping.exe',  # Pavlov VR
    'payday2_win32_release.exe',  # PAYDAY 2
    'payday_win32_release.exe',  # PAYDAY: The Heist
    'pbbg_win32.exe',  # Phantom Breaker: Battle Grounds
    'pcars.exe',  # Project CARS
    'pcars2avx.exe',  # Project CARS 2
    'pcars64.exe',  # Project CARS
    'peggleextreme.exe',  # Peggle Extreme
    'perpetuum.exe',  # Perpetuum
    'pickcrafter.exe',  # PickCrafter
    'pillarsofeternity.exe',  # Pillars of Eternity
    'pillarsofeternityii.exe',  # Pillars of Eternity II: Deadfire
    'pioneergame.exe',  # ARC Raiders
    'pirate.exe',  # Pirate101
    'pirate101.exe',  # Pirate101
    'pitpeople.exe',  # Pit People
    'pixark.exe',  # PixARK
    'pixel heroes - byte and magic.exe',  # Pixel Heroes: Byte & Magic
    'pixel_dungeons.exe',  # Pixel Dungeon
    'pla_toon-win64-shipping.exe',  # pla_toon
    'planetbase.exe',  # Planetbase
    'planetcoaster.exe',  # Planet Coaster
    'planetnomads.exe',  # Planet Nomads
    'planetside2_x64.exe',  # PlanetSide 2
    'planetside2_x86.exe',  # PlanetSide 2
    'plantsvszombies.exe',  # Plants vs. Zombies: Game of the Year
    'playbns.exe',  # Blade & Soul
    'playne-win64-shipping.exe',  # PLAYNE
    'playsnow.exe',  # SNOW
    'poi.exe',  # Poi
    'pokemon trading card game online.exe',  # Pokémon Trading Card Game Online
    'pokernight2.exe',  # Poker Night 2
    'pol.exe',  # FINAL FANTASY XI
    'police2.exe',  # This Is the Police 2
    'polybridge.exe',  # Poly Bridge
    'ponyisland.exe',  # Pony Island
    'poolians.exe',  # Real Pool 3D - Poolians
    'portal2.exe',  # Portal 2
    'portal_knights_x64.exe',  # Portal Knights
    'postal2.exe',  # POSTAL 2
    'postscriptum.exe',  # Squad 44
    'pragmata_sketchbook.exe',  # PRAGMATA
    'prey.exe',  # Prey
    'prison architect.exe',  # Prison Architect
    'project_rhombus.exe',  # Project Rhombus
    'projectg.exe',  # PangYa (NtreevSoft)
    'projectzomboid32.exe',  # Project Zomboid
    'projectzomboid64.exe',  # Project Zomboid
    'propwitchhuntmodule-win64-shipping.exe',  # Witch It
    'proteus.exe',  # Proteus
    'pso2.exe',  # PHANTASY STAR ONLINE 2
    'psobb.exe',  # Phantasy Star Online Blue Burst
    'psychonauts.exe',  # Psychonauts
    'punch club.exe',  # Punch Club
    'pw_game.exe',  # Prime World
    'pyre.exe',  # Pyre
    'pyrite heart.exe',  # Pyrite Heart
    'quake2.exe',  # Quake II
    'quake3.exe',  # Quake III
    'quakechampions.exe',  # Quake Champions
    'quakelive.exe',  # Quake Live
    'quakelive_steam.exe',  # Quake Live
    'quantumbreak.exe',  # Quantum Break
    'qubegame.exe',  # Q.U.B.E: Director's Cut
    'quiplash.exe',  # Quiplash
    'r5apex_dx12.exe',  # Apex Legends
    'r6vegas_game.exe',  # Tom Clancy's Rainbow Six Vegas
    'ra3ep1.exe',  # Command and Conquer: Red Alert 3
    'raceabit.exe',  # Race.a.bit
    'racethesun.exe',  # Race The Sun
    'rad-win64-shipping.exe',  # Rad Rodgers
    'radicalheights.exe',  # Radical Heights
    'raft.exe',  # Raft
    'rage.exe',  # RAGE
    'ragexe.exe',  # Ragnarok Online
    'raid.exe',  # RAID: Shadow Legends
    'railroads.exe',  # Sid Meier's Railroads!
    'railworks.exe',  # Train Simulator
    'rainbowsix.exe',  # Tom Clancy's Rainbow Six Siege X
    'rainbowsix_be.exe',  # Tom Clancy's Rainbow Six Siege X
    'rainbowsixgame.exe',  # Tom Clancy's Rainbow Six Siege X
    'rampage_knights.exe',  # Rampage Knights
    'rats.exe',  # Bad Rats
    'ravenfield.exe',  # Ravenfield
    'ravenshield.exe',  # Tom Clancy's Rainbow Six 3
    'rayman legends.exe',  # Rayman Legends
    'rayman origins.exe',  # Rayman Origins
    'rayman2.exe',  # Rayman 2 - The Great Escape
    'rct2.exe',  # RollerCoaster Tycoon 2: Triple Thrill Pack
    'rct3plus.exe',  # RollerCoaster Tycoon 3: Platinum!
    're5dx9.exe',  # Resident Evil 5 / Biohazard 5
    're7.exe',  # RESIDENT EVIL 7 biohazard / BIOHAZARD 7 resident evil
    'reactivedrop.exe',  # Alien Swarm: Reactive Drop
    'realm of the mad god.exe',  # Realm of the Mad God
    'realmgrinderdesktop.exe',  # Realm Grinder
    'reassemblyrelease.exe',  # Reassembly
    'rebelgalaxygog.exe',  # Rebel Galaxy
    'rebelgalaxysteam.exe',  # Rebel Galaxy
    'reboundarena.exe',  # Rebound Arena
    'reckoning.exe',  # Kingdoms of Amalur: Reckoning™
    'recore.exe',  # ReCore
    'recroom.exe',  # Rec Room
    'recroom_release.exe',  # Rec Room
    'redfaction.exe',  # Red Faction
    'reflex.exe',  # Reflex Arena
    'regularhumanbasketball.exe',  # Regular Human Basketball
    'reigns.exe',  # Reigns
    'reliccoh.exe',  # Company of Heroes
    'reliccoh2.exe',  # Company of Heroes 2
    'relicdow3.exe',  # Warhammer 40,000: Dawn of War III
    'relichunterszero.exe',  # Relic Hunters Zero
    'rememberinghowwemet.exe',  # A Kiss For The Petals - Remembering How We Met
    'rerev.exe',  # Resident Evil Revelations / Biohazard Revelations
    'retrocityrampage.exe',  # Retro City Rampage™ DX
    'reus.exe',  # Reus
    'revolt.exe',  # Re-Volt
    'rfg.exe',  # Red Faction Guerrilla Re-Mars-tered
    'rift.exe',  # RIFT
    'rift_x64.exe',  # RIFT
    'rimworld914win.exe',  # RimWorld
    'rimworldwin.exe',  # RimWorld
    'risen.exe',  # Risen
    'risen3.exe',  # Risen 3 - Titan Lords
    'risk of rain 2.exe',  # Risk of Rain 2
    'risk of rain.exe',  # Risk of Rain
    'rivalsofaether.exe',  # Rivals of Aether
    'rivergame-win64-shipping.exe',  # The Flame in the Flood
    'rks.exe',  # Rosenkreuzstilette
    'rks_e.exe',  # Rosenkreuzstilette
    'roa2-win64-shipping.exe',  # Rock of Ages 2
    'roblox.exe',  # Roblox
    'robloxplayerbeta.exe',  # Roblox
    'robocraft.exe',  # Robocraft
    'robocraftclient.exe',  # Robocraft
    'rocketleague.exe',  # Rocket League
    'rocksmith.exe',  # Rocksmith
    'rocksmith2014.exe',  # Rocksmith 2014
    'rogame.exe',  # Rising Storm/Red Orchestra 2 Multiplayer
    'roguelands.exe',  # Roguelands
    'roguelegacy.exe',  # Rogue Legacy
    'roguesystemsim.exe',  # Rogue System
    'rome2.exe',  # Total War: Rome 2
    'rometw.exe',  # Rome: Total War
    'rottr.exe',  # Rise of the Tomb Raider
    'rpgmv.exe',  # RPG Maker MV
    'rpgvxace.exe',  # RPG Maker VX Ace
    'ruiner-win64-shipping.exe',  # RUINER
    'runescape.exe',  # RuneScape
    'rustclient.exe',  # Rust
    'rvgl.exe',  # Re-Volt
    'rwby-ge.exe',  # RWBY: Grimm Eclipse
    'rwr_game.exe',  # RUNNING WITH RIFLES
    'rxgame-win64-shipping.exe',  # Gigantic
    'ryse.exe',  # Ryse: Son of Rome
    'sacred2.exe',  # Sacred 2 Gold
    'sacred3.exe',  # Sacred 3
    'safetyfirst.exe',  # Safety First!
    'saintsrowgatoutofhell.exe',  # Saints Row: Gat out of Hell
    'saintsrowiv.exe',  # Saints Row IV
    'saintsrowthethird.exe',  # Saints Row: The Third
    'saintsrowthethird_dx11.exe',  # Saints Row: The Third
    'sam2.exe',  # Serious Sam 2
    'sam3.exe',  # Serious Sam 3: BFE
    'sanctumgame-win32-shipping.exe',  # Sanctum 2
    'saofb-win64-shipping.exe',  # Sword Art Online: Fatal Bullet
    'satellitereignwindows.exe',  # Satellite Reign
    'satinav.exe',  # The Dark Eye: Chains of Satinav
    'sc2.exe',  # StarCraft II
    'sc2_x64.exe',  # StarCraft II
    'scpsl.exe',  # SCP: Secret Laboratory
    'scrapmechanic.exe',  # Scrap Mechanic
    'screencheat.exe',  # Screencheat
    'scum.exe',  # SCUM
    'sdhdship.exe',  # Sleeping Dogs: Definitive Edition
    'se4.exe',  # Space Empires IV Deluxe
    'secretponchosd3d11.exe',  # Secret Ponchos
    'secrets of grindea.exe',  # Secrets of Grindea
    'secretworldlegends.exe',  # Secret World Legends / The Secret World
    'secretworldlegendsdx11.exe',  # Secret World Legends / The Secret World
    'sekiro.exe',  # Sekiro™: Shadows Die Twice
    'selkis_x64.exe',  # Forsaken Remastered
    'settlers6.exe',  # The Settlers: Rise of an Empire
    'seum.exe',  # SEUM: Speedrunners from Hell
    'sf3clientfinal.exe',  # SpellForce 3
    'sgw3.exe',  # Sniper Ghost Warrior 3
    'sh3.exe',  # Silent Hunter 3
    'sh5.exe',  # Silent Hunter 5: Battle of the Atlantic
    'shadow tactics.exe',  # Shadow Tactics: Blades of the Shogun
    'shadowcomplex-win32-egl.exe',  # Shadow Complex Remastered
    'shadowcomplex-win32.exe',  # Shadow Complex Remastered
    'shadowofmordor.exe',  # Middle-earth: Shadow of Mordor
    'shadowofwar.exe',  # Middle-earth: Shadow of War
    'shadowrun.exe',  # Shadowrun / Shadowrun Returns
    'shadowverse.exe',  # Shadowverse
    'shadowwarrior2.exe',  # Shadow Warrior 2
    'shakes and fidget.exe',  # Shakes and Fidget
    "shantae and the pirate's curse.exe",  # Shantae and the Pirate's Curse
    'shantaecurse.exe',  # Shantae and the Pirate's Curse
    'shatteredskies.exe',  # Shattered Skies
    'shellshocklive.exe',  # ShellShock Live
    'shipping-thiefgame.exe',  # Thief
    'shippingpc-bmgame.exe',  # Batman: Arkham Asylum GOTY Edition
    'shippingpc-stormgame.exe',  # Bulletstorm
    'shock2.exe',  # System Shock 2
    'shodn.exe',  # Super House of Dead Ninjas
    'shogun2.exe',  # Total War: SHOGUN 2
    'shootergame-win32-shipping.exe',  # Dirty Bomb
    'shootergame.exe',  # ARK: Survival Evolved
    'shootergame_be.exe',  # ARK: Survival Evolved
    'shooterultimate.exe',  # PixelJunk™ Shooter Ultimate
    'shootyskies.exe',  # Shooty Skies
    'shovelknight.exe',  # Shovel Knight
    'silence.exe',  # Silence
    'simcity.exe',  # SimCity™
    'simpleplanes.exe',  # SimplePlanes
    'simpsons.exe',  # The Simpsons Hit & Run(TM)
    'sims2ep9.exe',  # The Sims 2: Ultimate Collection
    'sinemoraex.exe',  # Sine Mora EX
    'sins of a solar empire rebellion.exe',  # Sins of a Solar Empire: Rebellion
    'skilltree.exe',  # Skilltree Saga
    'skullgirls.exe',  # Skullgirls
    'skydrift.exe',  # SkyDrift
    'skyforge.exe',  # Skyforge
    'slap city.exe',  # Slap City
    'slaythespire.exe',  # Slay the Spire
    'slime-san.exe',  # Slime-san
    'slimerancher.exe',  # Slime Rancher
    'smite.exe',  # SMITE
    'smiteeac.exe',  # SMITE
    'sniperelite3_mantle.exe',  # Sniper Elite 3
    'sniperelite4.exe',  # Sniper Elite 4
    'sniperelite4_dx11.exe',  # Sniper Elite 4
    'sniperelite4_dx12.exe',  # Sniper Elite 4
    'sniperghostwarrior2.exe',  # Sniper Ghost Warrior 2
    'soma.exe',  # Soma
    'songbringer.exe',  # Songbringer
    'sonic adventure dx.exe',  # Sonic Adventure DX
    'sonic2app.exe',  # Sonic Adventure 2
    'sonicgenerations.exe',  # Sonic Generations
    'sonicmania.exe',  # Sonic Mania
    'sotgame.exe',  # Sea of Thieves
    'sottr.exe',  # Shadow of the Tomb Raider
    'soulaxiom.exe',  # Soul Axiom
    'soulcaliburvi.exe',  # SOULCALIBUR VI
    'soulcraft.exe',  # SoulCraft
    'soulstorm.exe',  # Warhammer 40,000: Dawn of War - Soulstorm
    'soulworker100.exe',  # SoulWorker
    'south park - the stick of truth.exe',  # South Park The Stick of Truth
    'southpark_tfbw.exe',  # South Park Fractured But Whole
    'sp25-cod.exe',  # Call of Duty® Black Ops 7
    'spacechem.exe',  # SpaceChem
    'spaceengineers.exe',  # Space Engineers
    'spacegame-win64-shipping.exe',  # Fractured Space
    'spacehulkgame-win64-shipping.exe',  # Space Hulk: Deathwing - Enhanced Edition
    'spacemarine.exe',  # Warhammer 40,000: Space Marine
    'spazgame.exe',  # Space Pirates and Zombies
    'specopstheline.exe',  # Spec Ops: The Line
    'speedrunners.exe',  # SpeedRunners
    'spellbreak.exe',  # Spellbreak
    'spellcasterschronicles.exe',  # Spellcasters Chronicles
    'spellforce.exe',  # SpellForce: Platinum Edition
    'spelunky.exe',  # Spelunky
    'spintires.exe',  # Spintires
    'spitfiredashboard.exe',  # Orcs Must Die!
    'splintercell3.exe',  # Tom Clancy's Splinter Cell Chaos Theory
    'sporeapp.exe',  # Spore
    'sprintvector-win64-shipping.exe',  # Sprint Vector
    'spyparty.exe',  # SpyParty
    'squad22.exe',  # Meridian: Squad 22
    'sr2_pc.exe',  # Saints Row 2
    'srhk.exe',  # Shadowrun: Hong Kong
    'ssf2.exe',  # Super Smash Flash 2 Beta
    'ssfiv.exe',  # Ultra Street Fighter IV
    'sshock.exe',  # System Shock: Enhanced Edition
    'star trek online.exe',  # Star Trek Online
    'starbound.exe',  # Starbound
    'starbound_opengl.exe',  # Starbound
    'starcitizen.exe',  # Star Citizen
    'starcraft ii.exe',  # StarCraft II
    'starcraft.exe',  # StarCraft
    'stardew valley.exe',  # Stardew Valley
    'starfront.exe',  # Triangle
    'starwarsbattlefrontii.exe',  # STAR WARS™ Battlefront™ II
    'starwarsg.exe',  # STAR WARS™ Empire at War: Gold Pack
    'starwarsjedifallenorder.exe',  # STAR WARS Jedi: Fallen Order™
    'stateofdecay.exe',  # State of Decay: Year-One
    'steeldivision.exe',  # Steel Division: Normandy 44
    'steep.exe',  # Steep
    'steinsgate.exe',  # STEINS;GATE
    'stellarimpact.exe',  # Stellar Impact
    'stellaris.exe',  # Stellaris
    'steredenn.exe',  # Steredenn
    'stickfight.exe',  # Stick Fight: The Game
    'stonehearth.exe',  # Stonehearth
    'stoneshard.exe',  # Stoneshard
    'stories.exe',  # Stories: The Path of Destinies
    'stormheartsteam-win64-shipping.exe',  # Storm Lancers
    'stormlancersdemo.exe',  # Storm Lancers
    'stormlancersdemosteam-win64-shipping.exe',  # Storm Lancers
    'strafe.exe',  # STRAFE
    'stranger.exe',  # Oddworld: Stranger's Wrath
    'streetfighterv.exe',  # Street Fighter V
    'streetfightervbeta-win64-shipping.exe',  # Street Fighter V
    'streetsofrogue.exe',  # Streets of Rogue
    'strife-ve.exe',  # Strife: Veteran Edition
    'strife.exe',  # Strife
    'strinova.exe',  # Strinova
    'stronghold crusader.exe',  # Stronghold Crusader HD
    'styx2-win64-shipping.exe',  # Styx: Shards of Darkness
    'styxgame.exe',  # Styx: Master of Shadows
    'subnautica.exe',  # Subnautica
    'subnauticazero.exe',  # Subnautica: Below Zero
    'suguri.exe',  # Suguri
    'summercamp.exe',  # Friday the 13th: The Game
    'sundered.exe',  # Sundered
    'sunless skies.exe',  # Sunless Skies
    'super treasure arena.exe',  # Super Treasure Arena
    'superflight.exe',  # Superflight
    'superhexagon.exe',  # Super Hexagon
    'superhot.exe',  # Superhot
    'superhotvr.exe',  # SUPERHOT VR
    'supermeatboy.exe',  # Super Meat Boy
    'supermncgameclient.exe',  # Super Monday Night Combat
    'supervive-win64-shipping.exe',  # SUPERVIVE
    'supervive.exe',  # SUPERVIVE
    'supremecommander.exe',  # Supreme Commander: Forged Alliance
    'supremecommander2.exe',  # Supreme Commander 2
    'survarium.exe',  # Survarium
    'survive-win64-shipping.exe',  # SURV1V3
    'survivor.exe',  # Shadowgrounds: Survivor
    'svencoop.exe',  # Sven Co-op
    'swat4.exe',  # SWAT 4
    'swat4x.exe',  # SWAT 4
    'sweaw.exe',  # STAR WARS™ Empire at War: Gold Pack
    'swgbg.exe',  # STAR WARS™ Galactic Battlegrounds Saga
    'swgbwide_x1.exe',  # STAR WARS™ Galactic Battlegrounds Saga
    'swiftkit-rs.exe',  # RuneScape
    'swkotor.exe',  # STAR WARS™ Knights of the Old Republic
    'swkotor2.exe',  # STAR WARS™ Knights of the Old Republic™ II: The Sith Lords™
    'swordandsworcery_pc.exe',  # Superbrothers: Sword & Sworcery EP
    'swordcoast.exe',  # Sword Coast Legends
    'swrepubliccommando.exe',  # STAR WARS™ Republic Commando™
    'swtor.exe',  # STAR WARS: The Old Republic
    'synergy.exe',  # Synergy
    'synthetik.exe',  # SYNTHETIK
    'system shock.exe',  # System Shock: Enhanced Edition
    'system shock2.exe',  # System Shock 2
    't-engine.exe',  # Tales of Maj'Eyal
    't6mp.exe',  # Call of Duty: Black Ops II
    't6sp.exe',  # Call of Duty: Black Ops / Call of Duty: Black Ops II
    't6zm.exe',  # Call of Duty: Black Ops II
    'tabletop simulator.exe',  # Tabletop Simulator
    'tales of berseria.exe',  # Tales of Berseria
    'tales of zestiria.exe',  # Tales of Zestiria
    'talisman.exe',  # Talisman: Digital Edition
    'talos.exe',  # The Talos Principle
    'tanki online.exe',  # Tanki Online
    'tbl-win64-shipping.exe',  # Mirage: Arcane Warfare
    'tds.exe',  # Infantry
    'tekkengame-win64-shipping.exe',  # TEKKEN 7
    'temtem.exe',  # Temtem
    'tera.exe',  # TERA
    'terraria.exe',  # Terraria
    'terratechwin32.exe',  # TerraTech
    'tesv.exe',  # The Elder Scrolls V: Skyrim
    'tesv_original.exe',  # The Elder Scrolls V: Skyrim
    'tetris.exe',  # Tetris
    'tew2.exe',  # The Evil Within 2
    'tfil.exe',  # The Floor is Lava
    'th123.exe',  # Touhou 12.3: Hisoutensoku
    'th123e.exe',  # Touhou 12.3: Hisoutensoku
    'th125.exe',  # Touhou 12.5: Double Spoiler
    'th125e.exe',  # Touhou 12.5: Double Spoiler
    'th128.exe',  # Touhou 12.8: Great Fairy Wars
    'th128e.exe',  # Touhou 12.8: Great Fairy Wars
    'the banner saga 2.exe',  # The Banner Saga 2
    'the banner saga 3.exe',  # Banner Saga 3
    'the banner saga.exe',  # The Banner Saga
    'the dig.exe',  # The Dig®
    'the division.exe',  # Tom Clancy's The Division
    'the elder scrolls legends.exe',  # The Elder Scrolls: Legends
    'the jackbox party pack 2.exe',  # The Jackbox Party Pack 2
    'the jackbox party pack 3.exe',  # The Jackbox Party Pack 3
    'the jackbox party pack 4.exe',  # The Jackbox Party Pack 4
    'the universim.exe',  # The Universim
    'thebureau.exe',  # The Bureau: XCOM Declassified
    'thecrew.exe',  # The Crew
    'thecrew2.exe',  # The Crew 2
    'thedivision.exe',  # Tom Clancy's The Division
    'theendisnigh.exe',  # The End Is Nigh
    'theescapists.exe',  # The Escapists
    'theescapists2.exe',  # The Escapists 2
    'theforest.exe',  # The Forest
    'thehunter.exe',  # theHunter Classic
    'thehuntercotw_f.exe',  # theHunter™: Call of the Wild
    'theinnerworld.exe',  # The Inner World
    'thenewz.exe',  # Infestation: The New Z
    'thepark.exe',  # The Park
    'thesecretworld.exe',  # The Secret World
    'thesecretworlddx11.exe',  # The Secret World
    'thesurge.exe',  # The Surge
    'thewalkingdead2.exe',  # The Walking Dead: Season Two
    'thewolfamongus.exe',  # The Wolf Among Us
    'theyarebillions.exe',  # They Are Billions
    'this war of mine.exe',  # This War of Mine
    'thmhj.exe',  # TouHou Makuka Sai ~ Fantastic Danmaku Festival
    'thomaswasalone.exe',  # Thomas Was Alone
    'thronebreaker.exe',  # Thronebreaker
    'throneoflies.exe',  # Throne of Lies
    'thug2.exe',  # Tony Hawk's Underground 2
    'tibia.exe',  # Tibia
    'ticket to ride.exe',  # Ticket to Ride
    'timeclickers.exe',  # Time Clickers
    'titanfall.exe',  # Titanfall™
    'titanfall2.exe',  # Titanfall 2
    'tjpp.exe',  # The Jackbox Party Pack
    'tkom.exe',  # Take On Mars
    'tld.exe',  # The Long Dark
    'tljh-win64-shipping.exe',  # The Long Journey Home
    'tlr.exe',  # The Last Remnant
    'tmforever.exe',  # TrackMania Nations Forever
    'to the moon.exe',  # To the Moon
    'tomb2.exe',  # Tomb Raider II
    'tomb3.exe',  # Tomb Raider III: Adventures of Lara Croft
    'tomb4.exe',  # Tomb Raider: The Last Revelation
    'tombraider.exe',  # Tomb Raider
    'toothandtail.exe',  # Tooth and Tail
    'torchlight.exe',  # Torchlight
    'torchlight2.exe',  # Torchlight II
    'toren.exe',  # Toren
    'toribash.exe',  # Toribash
    'torment.exe',  # Planescape: Torment
    'tormentorxpunisher.exe',  # Tormentor❌Punisher
    'tormentorxpunishergit.exe',  # Tormentor❌Punisher
    'totallyaccuratebattlegrounds.exe',  # Totally Accurate Battlegrounds
    'tower-win64-shipping.exe',  # Tower Unite
    'towerfall.exe',  # TowerFall Ascension
    'towerofguns2-win64-shipping.exe',  # MOTHERGUNSHIP
    'townofsalem.exe',  # Town of Salem
    'townsmen.exe',  # Townsmen
    'tph.exe',  # Two Point Hospital
    'tq.exe',  # Titan Quest Anniversary Edition
    'tra.exe',  # Tomb Raider: Anniversary
    'trackmaniaturbo.exe',  # Trackmania Turbo
    'traktor.amalgam.app.exe',  # Gear Up
    'transistor.exe',  # Transistor
    'transportfever.exe',  # Transport Fever
    'traod_p4.exe',  # Tomb Raider (VI): The Angel of Darkness
    'trappeddeadlockdown.exe',  # Trapped Dead: Lockdown
    'trgame.exe',  # Tales Runner
    'trials_fusion.exe',  # Trials Fusion
    'trialsblooddragon.exe',  # Trials of the Blood Dragon
    'tribesascend.exe',  # Tribes: Ascend
    'trickytowers.exe',  # Tricky Towers
    'trine2_32bit.exe',  # Trine 2: Complete Story
    'trine3_32bit.exe',  # Trine 3: The Artifacts of Power
    'trine3_64bit.exe',  # Trine 3: The Artifacts of Power
    'tripletown.exe',  # Triple Town
    'tristoy.exe',  # TRISTOY
    'tropico3.exe',  # Tropico 3
    'tropico4.exe',  # Tropico 4
    'trove.exe',  # Trove
    'tru.exe',  # Tomb Raider: Underworld
    'trulon.exe',  # Trulon: The Shadow Engine
    'ts3.exe',  # The Sims 3
    'ts3w.exe',  # The Sims 3
    'ts4.exe',  # The Sims 4
    'ts4_dx9_x64.exe',  # The Sims 4
    'ts4_x64.exe',  # The Sims 4
    'tsa.exe',  # Touhou Sky Arena
    'tslgame.exe',  # PLAYERUNKNOWN'S BATTLEGROUNDS
    'tslgame_be.exe',  # PLAYERUNKNOWN'S BATTLEGROUNDS
    'turmoil_pc_full.exe',  # Turmoil
    'twinsector_steam.exe',  # Twin Sector
    'twwse.exe',  # The Whispered World Special Edition
    'tyranny.exe',  # Tyranny
    'ultimate custom night.exe',  # Ultimate Custom Night
    'ultimatechickenhorse.exe',  # Ultimate Chicken Horse
    'underlords.exe',  # Dota Underlords
    'undertale.exe',  # Undertale
    'undying.exe',  # Clive Barker's Undying
    'universe sandbox x64.exe',  # Universe Sandbox
    'unleash.exe',  # Unleash
    'uno.exe',  # UNO
    'unravel.exe',  # Unravel
    'unreal.exe',  # Unreal Gold
    'unrealtournament.exe',  # Unreal Tournament
    'unturned.exe',  # Unturned
    'unturned_be.exe',  # Unturned
    'uplink.exe',  # Uplink
    'ut3.exe',  # Unreal Tournament 3
    'uurnog.exe',  # Uurnog Uurnlimited
    'va-11 hall a.exe',  # VA-11 HALL-A
    'valkyria.exe',  # Valkyria Chronicles™
    'vampire.exe',  # Vampire: The Masquerade - Bloodlines
    'verdun.exe',  # Verdun
    'vermintide.exe',  # Warhammer: End Times - Vermintide
    'victoria.exe',  # Victoria I
    'victoria2.exe',  # Victoria II
    'vindictus.exe',  # Vindictus
    'vindictus_x64.exe',  # Vindictus
    'visage-win64-shipping.exe',  # Visage
    'vngame.exe',  # Rising Storm 2: Vietnam
    'vvvvvv.exe',  # VVVVVV
    'wa.exe',  # Worms Armageddon
    'wakfu.exe',  # WAKFU
    'walkingdead101.exe',  # The Walking Dead
    'walkingdead4.exe',  # The Walking Dead: The Final Season
    'war-win64-shipping.exe',  # Foxhole
    'war3.exe',  # Warcraft III
    'warcraft iii.exe',  # Warcraft III
    'warframe.exe',  # Warframe
    'warframe.x64.exe',  # Warframe
    'wargame3.exe',  # Wargame: Red Dragon
    'warhammer 40000 space marine 2.exe',  # Warhammer 40,000: Space Marine 2
    'warhammer2.exe',  # Total War: WARHAMMER II
    'warhammer_x64_11.exe',  # Warhammer 40,000: Inquisitor - Martyr
    'warrobots.exe',  # War Robots
    'warzone2100.exe',  # Warzone 2100
    'watch_dogs.exe',  # Watch_Dogs
    'watchdogs2.exe',  # Watch_Dogs 2
    'waveland.exe',  # WaveLand
    'wc3.exe',  # Warcraft III
    'we were here too.exe',  # We Were Here Too
    'we were here.exe',  # We Were Here
    'weneedtogodeeper.exe',  # We Need to Go Deeper
    'wesnoth.exe',  # Battle for Wesnoth
    'west of loathing.exe',  # West of Loathing
    'wftogame.exe',  # War for the Overworld
    'where winds meet.exe',  # Where Winds Meet
    'whitesilence-win64-shipping.exe',  # Fade to Silence
    'whosyourdaddy.exe',  # Who's Your Daddy
    'wildeight.exe',  # The Wild Eight
    'wildstar.exe',  # WildStar
    'wildstar64.exe',  # WildStar
    'windscape.exe',  # Windscape
    'wings of vi.exe',  # Wings of Vi
    'witcher.exe',  # The Witcher: Enhanced Edition
    'witcher2.exe',  # The Witcher 2: Assassins of Kings Enhanced Edition
    'witcher3.exe',  # The Witcher 3: Wild Hunt
    'witn.exe',  # The Lord of the Rings: War in the North
    'witness64_d3d11.exe',  # The Witness
    'wizard101.exe',  # Wizard101
    'wizardgraphicalclient.exe',  # Wizard101
    'wizardoflegend.exe',  # Wizard of Legend
    'wl2.exe',  # Wasteland 2: Director's Cut
    'wolcen.exe',  # Wolcen: Lords of Mayhem
    'wolfmp.exe',  # Return To Castle Wolfenstein
    'wolfneworder_x64.exe',  # Wolfenstein: The New Order
    'wolfoldblood_x32.exe',  # Wolfenstein: The Old Blood
    'wolfoldblood_x64.exe',  # Wolfenstein: The Old Blood
    'wolfoldblood_x86.exe',  # Wolfenstein: The Old Blood
    'wolfsp.exe',  # Return To Castle Wolfenstein
    'wonder wickets.exe',  # Wonder Wickets
    'wonderwickets-release.exe',  # Wonder Wickets
    'worldoftanks.exe',  # World of Tanks
    'worldofwarplanes.exe',  # World of Warplanes
    'worldofwarships.exe',  # World of Warships
    'worldsadrift.exe',  # Worlds Adrift
    'wormis.exe',  # Worm.is: The Game
    'worms w.m.d.exe',  # Worms W.M.D
    'wormsrevolution.exe',  # Worms Revolution
    'wotblitz.exe',  # World of Tanks Blitz
    'wowclassic.exe',  # World of Warcraft Classic
    'wreckfest.exe',  # Next Car Game: Wreckfest
    'wreckfest_x64.exe',  # Next Car Game: Wreckfest
    'wulverblade.exe',  # Wulverblade
    'wuthering waves.exe',  # Wuthering Waves
    'ww3-win64-shipping.exe',  # World War 3
    'wwe2k18_x64.exe',  # WWE 2K18
    'wwm.exe',  # Where Winds Meet
    'wz2100.exe',  # Warzone 2100
    'x-plane.exe',  # X-Plane 11
    'xcom2.exe',  # XCOM 2
    'xcomew.exe',  # XCOM Enemy Unknown
    'xcomgame.exe',  # XCOM Enemy Unknown
    'xenonauts.exe',  # Xenonauts
    'xonotic.exe',  # Xonotic
    'yakuza0.exe',  # Yakuza 0
    'yetanotherzombiedefense.exe',  # Yet Another Zombie Defense
    'ylands.exe',  # Ylands
    'yookalaylee64.exe',  # Yooka-Laylee
    'youtuberslife.exe',  # Youtubers Life
    'zandronum.exe',  # Zandronum
    'zat.exe',  # Zombie Army Trilogy
    'zeus-win64-shipping.exe',  # Zeus' Battlegrounds
    'zombidle.exe',  # Zombidle
    'zoneue4-win64-shipping.exe',  # Mutant Year Zero: Road to Eden
    'zwiftapp.exe',  # Zwift
}
