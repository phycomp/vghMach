from moviepy.editor import TextClip, CompositeVideoClip
from textwrap import wrap

def create_text_animation(text, duration=5):
    # 文字自动换行与样式
    wrapped_text = "\n".join(wrap(text, width=30))
    txt_clip = TextClip(wrapped_text, 
                       fontsize=45, 
                       color='white',
                       font='fonts/NotoSansCJKtc-Bold',
                       stroke_color='#2c3e50',
                       stroke_width=1.5)
    
    # 动态入场效果
    return txt_clip.set_position(('center','bottom'))\
                  .set_duration(duration)\
                  .crossfadein(1)\
                  .crossfadeout(1)\
                  .fx(vfx.colorx, 1.2)
