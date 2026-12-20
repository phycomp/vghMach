from moviepy.editor import ImageSequenceClip, AudioFileClip
import audiostack

def generate_video(images, texts, output_path):
    # 图像序列处理
    enhanced_images = [ImageEnhancer().process_image(img) for img in images]
    
    # 创建视频片段
    clips = []
    for idx, img in enumerate(enhanced_images):
        # 图片展示片段
        img_clip = ImageSequenceClip([img], durations=[5])
        
        # 文字动画叠加
        txt_anim = create_text_animation(texts[idx])
        composite = CompositeVideoClip([img_clip, txt_anim])
        clips.append(composite)
    
    # 添加转场效果
    final_clip = concatenate_videoclips(clips, 
                                      transition=make_transition('slide', 
                                                                 duration=1,
                                                                 offset=0.5))
    
    # 智能添加背景音乐
    audio = audiostack.Synthesize(text="").select_music('upbeat')
    final_clip = final_clip.set_audio(audio)
    
    # 输出4K视频
    final_clip.write_videofile(output_path, 
                             codec='libx264', 
                             fps=24,
                             threads=8,
                             preset='slow',
                             bitrate='50M')
