"""""
every setting for the pi controller is in this one file.
measure by seconds not lliters, keep everything variable. (how long a pump settings takes to reach the #CHECKPOINT and #TARGET on the rig we actually get.)
"""""


from pathlib import Path
#-----------------------------------------
# use bcm numbers not physical pin positon 1-40. (ex- GPI017)
# leave as none until wiring is done. any required pin is still none so i dont drive a pin by accident.
#-----------------------------------------


pump_relay_pin = None #output to the relay module
checkpoint_pin = None #checkpoint float (dry contact)
target_pin = None #spare dry contact on relay CR-T from the safety panel. 
start_pin = None #spare dry contact from the panel start button if we get one

#-----------------------------------------

relay_active_high = False
start_closes_when_pressed = True
checkpoint_closes_when_tripped = True
target_closes_when_tripped = True
