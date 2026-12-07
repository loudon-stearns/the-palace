-- LDN RTM: one click to the recording control panel (Loudon, 2026-12-07: "lets make sure I have an
-- easy way to get to our loudon live RTM, I have been asking you to reveal it").
-- If the panel is answering on its port, open it; if not, start it first -- in the background, from
-- the palace's main checkout, logging to ~/Library/Logs -- then open it. The panel outlives this app.
-- make-app.sh fills the @@...@@ values and builds the app; edit this file, not the app.

property panelDir : "@@PANEL_DIR@@"
property pythonPath : "@@PYTHON@@"
property toolPath : "@@PATH@@"
property panelURL : "http://127.0.0.1:4477"
property logFile : "@@LOG@@"

on panelUp()
	try
		return (do shell script "curl -s -m 1 -o /dev/null -w '%{http_code}' " & panelURL & "/status") is "200"
	on error
		return false
	end try
end panelUp

on run
	if not panelUp() then
		-- the panel shells out to ffmpeg and osascript by name: give it the PATH a Terminal has
		do shell script "cd " & quoted form of panelDir & " && export PATH=" & quoted form of toolPath & ¬
			" && nohup " & quoted form of pythonPath & " panel.py --no-open >> " & quoted form of logFile & " 2>&1 &"
		repeat 60 times
			delay 0.25
			if panelUp() then exit repeat
		end repeat
	end if
	if panelUp() then
		open location panelURL
	else
		display dialog "The LDN RTM panel did not start." & return & return & "Its log: " & logFile ¬
			buttons {"OK"} default button 1 with icon caution
	end if
end run
