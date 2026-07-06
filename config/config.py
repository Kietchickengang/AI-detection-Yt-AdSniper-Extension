sleep_time = 2
play_speed = 16
max_wait_time = 31
default_sample_amount = 77

train_menu_setting = [
    "lang=vi",
    "mute-audio", 
    "incognito",
    "autoplay-policy=no-user-gesture-required",
]

skip_btn_pattern = ".ytp-ad-skip-button, .ytp-ad-skip-button-modern, .ytp-skip-ad-button"

quality_setting_script = """
    try {document.getElementById('movie_player').setPlaybackQualityRange('tiny', 'tiny');} 
    catch (err) {console.log(err)}
"""

speed_setting_script = f"document.querySelector('video').playbackRate = {play_speed}.0;"

train_custom_option = [
    quality_setting_script,
    speed_setting_script,
]

