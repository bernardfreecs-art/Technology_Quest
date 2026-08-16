import pygame
import random
import sys
import math
import wave
import struct
import os

pygame.init()

# ------------------------------------------------------------
# OPTIONAL PROCEDURAL AUDIO
# Creates tiny WAV files automatically, so no external assets
# are required. If audio is unavailable, the game still runs.
# ------------------------------------------------------------
audio_enabled = False
click_sound = dice_sound = correct_sound = wrong_sound = move_sound = None

def make_tone(path, frequency, duration, volume=0.18, second_frequency=None):
    try:
        rate = 22050
        frames = int(rate * duration)
        with wave.open(path, 'w') as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2)
            wf.setframerate(rate)
            for i in range(frames):
                t = i / rate
                f = frequency if second_frequency is None else (frequency if (i // 900) % 2 == 0 else second_frequency)
                envelope = min(1.0, i / max(1, int(rate*0.02))) * min(1.0, (frames-i) / max(1, int(rate*0.05)))
                value = int(32767 * volume * envelope * math.sin(2*math.pi*f*t))
                wf.writeframes(struct.pack('<h', value))
    except Exception:
        pass

def setup_audio():
    global audio_enabled, click_sound, dice_sound, correct_sound, wrong_sound, move_sound
    try:
        pygame.mixer.init()
        audio_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '_audio')
        os.makedirs(audio_dir, exist_ok=True)
        specs = {
            'click': (520, 0.07, 0.12, None),
            'dice': (220, 0.18, 0.15, 330),
            'correct': (660, 0.22, 0.16, 880),
            'wrong': (220, 0.25, 0.14, 160),
            'move': (430, 0.06, 0.08, None),
        }
        sounds = {}
        for name,(freq,dur,vol,f2) in specs.items():
            path=os.path.join(audio_dir, name+'.wav')
            if not os.path.exists(path):
                make_tone(path,freq,dur,vol,f2)
            sounds[name]=pygame.mixer.Sound(path)
        click_sound=sounds['click']; dice_sound=sounds['dice']; correct_sound=sounds['correct']
        wrong_sound=sounds['wrong']; move_sound=sounds['move']
        audio_enabled=True
        # Soft looping ambient chord: generated once.
        music_path=os.path.join(audio_dir,'ambient.wav')
        if not os.path.exists(music_path):
            rate=22050; duration=12; frames=int(rate*duration)
            with wave.open(music_path,'w') as wf:
                wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(rate)
                notes=[220.0,277.18,329.63,440.0]
                for i in range(frames):
                    t=i/rate
                    sample=sum(math.sin(2*math.pi*f*t) for f in notes)/len(notes)
                    slow=0.45+0.25*math.sin(2*math.pi*t/6)
                    value=int(32767*0.045*slow*sample)
                    wf.writeframes(struct.pack('<h',value))
        pygame.mixer.music.load(music_path)
        pygame.mixer.music.set_volume(0.22)
        pygame.mixer.music.play(-1)
    except Exception:
        audio_enabled=False

def play_sound(sound):
    if audio_enabled and sound:
        try: sound.play()
        except Exception: pass

setup_audio()

WIDTH, HEIGHT = 1200, 750
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Technology Quest — Evolution of Educational Technology")
clock = pygame.time.Clock()

WHITE=(255,255,255); BLACK=(25,25,25)
BLUE=(70,130,220); LIGHT_BLUE=(220,235,255)
GREEN=(70,180,90); LIGHT_GREEN=(215,245,220)
RED=(220,70,70); LIGHT_RED=(250,220,220)
YELLOW=(240,195,50); LIGHT_YELLOW=(255,245,190)
PURPLE=(145,90,190); GRAY=(220,220,220)
DARK_GRAY=(100,100,100)
RABBIT_COLOR=(240,180,200); RABBIT_DARK=(170,80,115)
FROG_COLOR=(90,190,100); FROG_DARK=(40,120,50)

FONT_SMALL=pygame.font.Font(None,22)
FONT=pygame.font.Font(None,28)
FONT_MEDIUM=pygame.font.Font(None,34)
FONT_LARGE=pygame.font.Font(None,46)
FONT_TITLE=pygame.font.Font(None,58)

# QUESTION BANK
DIFFICULTY_QUESTIONS = {'EASY': {1: {'question': 'Which option best describes Ancient oral teaching?', 'choices': {'A': 'a method for replacing all schools', 'B': 'a form of classroom decoration', 'C': 'passing knowledge from one person to another by speaking', 'D': 'a type of sports equipment'}, 'answer': 'C'}, 2: {'question': 'Which period is most closely associated with Ancient oral teaching?', 'choices': {'A': 'Only the future', 'B': 'Only the Stone Age', 'C': 'Ancient Period', 'D': 'No period at all'}, 'answer': 'C'}, 3: {'question': 'What is Ancient oral teaching mainly connected with in educational technology?', 'choices': {'A': 'Stopping communication', 'B': 'Removing teachers', 'C': 'passing knowledge from one person to another by speaking', 'D': 'Eliminating learning'}, 'answer': 'C'}, 4: {'question': 'Which option best describes papyrus?', 'choices': {'A': 'a method for replacing all schools', 'B': 'providing a writing surface', 'C': 'a type of sports equipment', 'D': 'a form of classroom decoration'}, 'answer': 'B'}, 5: {'question': 'Which period is most closely associated with papyrus?', 'choices': {'A': 'Only the Stone Age', 'B': 'Only the future', 'C': 'Ancient Period', 'D': 'No period at all'}, 'answer': 'C'}, 6: {'question': 'What is papyrus mainly connected with in educational technology?', 'choices': {'A': 'Removing teachers', 'B': 'Stopping communication', 'C': 'providing a writing surface', 'D': 'Eliminating learning'}, 'answer': 'C'}, 7: {'question': 'Which option best describes wax tablets?', 'choices': {'A': 'a form of classroom decoration', 'B': 'providing a reusable writing surface', 'C': 'a method for replacing all schools', 'D': 'a type of sports equipment'}, 'answer': 'B'}, 8: {'question': 'Which period is most closely associated with wax tablets?', 'choices': {'A': 'Ancient Period', 'B': 'Only the Stone Age', 'C': 'No period at all', 'D': 'Only the future'}, 'answer': 'A'}, 9: {'question': 'What is wax tablets mainly connected with in educational technology?', 'choices': {'A': 'Removing teachers', 'B': 'Eliminating learning', 'C': 'providing a reusable writing surface', 'D': 'Stopping communication'}, 'answer': 'C'}, 10: {'question': 'Which option best describes writing systems?', 'choices': {'A': 'a form of classroom decoration', 'B': 'a method for replacing all schools', 'C': 'preserving and communicating information', 'D': 'a type of sports equipment'}, 'answer': 'C'}, 11: {'question': 'Which period is most closely associated with writing systems?', 'choices': {'A': 'Ancient Period', 'B': 'No period at all', 'C': 'Only the Stone Age', 'D': 'Only the future'}, 'answer': 'A'}, 12: {'question': 'What is writing systems mainly connected with in educational technology?', 'choices': {'A': 'Stopping communication', 'B': 'preserving and communicating information', 'C': 'Eliminating learning', 'D': 'Removing teachers'}, 'answer': 'B'}, 13: {'question': 'Which statement about writing systems is most appropriate?', 'choices': {'A': 'It made communication impossible.', 'B': 'It contributed to the way knowledge is taught, stored, or accessed.', 'C': 'It had no connection to learning.', 'D': 'It was created only for entertainment.'}, 'answer': 'B'}, 14: {'question': 'Which option best describes manuscripts?', 'choices': {'A': 'a type of sports equipment', 'B': 'a method for replacing all schools', 'C': 'preserving written knowledge by hand', 'D': 'a form of classroom decoration'}, 'answer': 'C'}, 15: {'question': 'Which period is most closely associated with manuscripts?', 'choices': {'A': 'Only the Stone Age', 'B': 'No period at all', 'C': 'Medieval Period', 'D': 'Only the future'}, 'answer': 'C'}, 16: {'question': 'What is manuscripts mainly connected with in educational technology?', 'choices': {'A': 'Stopping communication', 'B': 'preserving written knowledge by hand', 'C': 'Eliminating learning', 'D': 'Removing teachers'}, 'answer': 'B'}, 17: {'question': 'Which statement about manuscripts is most appropriate?', 'choices': {'A': 'It contributed to the way knowledge is taught, stored, or accessed.', 'B': 'It was created only for entertainment.', 'C': 'It had no connection to learning.', 'D': 'It made communication impossible.'}, 'answer': 'A'}, 18: {'question': 'Which option best describes parchment?', 'choices': {'A': 'a type of sports equipment', 'B': 'a form of classroom decoration', 'C': 'providing a durable writing material', 'D': 'a method for replacing all schools'}, 'answer': 'C'}, 19: {'question': 'Which period is most closely associated with parchment?', 'choices': {'A': 'Only the Stone Age', 'B': 'Medieval Period', 'C': 'Only the future', 'D': 'No period at all'}, 'answer': 'B'}, 20: {'question': 'What is parchment mainly connected with in educational technology?', 'choices': {'A': 'Stopping communication', 'B': 'Eliminating learning', 'C': 'Removing teachers', 'D': 'providing a durable writing material'}, 'answer': 'D'}, 21: {'question': 'Which statement about parchment is most appropriate?', 'choices': {'A': 'It had no connection to learning.', 'B': 'It contributed to the way knowledge is taught, stored, or accessed.', 'C': 'It was created only for entertainment.', 'D': 'It made communication impossible.'}, 'answer': 'B'}, 22: {'question': 'Which option best describes universities?', 'choices': {'A': 'organizing higher education and scholarship', 'B': 'a method for replacing all schools', 'C': 'a type of sports equipment', 'D': 'a form of classroom decoration'}, 'answer': 'A'}, 23: {'question': 'Which period is most closely associated with universities?', 'choices': {'A': 'Medieval Period', 'B': 'No period at all', 'C': 'Only the Stone Age', 'D': 'Only the future'}, 'answer': 'A'}, 24: {'question': 'What is universities mainly connected with in educational technology?', 'choices': {'A': 'Removing teachers', 'B': 'organizing higher education and scholarship', 'C': 'Stopping communication', 'D': 'Eliminating learning'}, 'answer': 'B'}, 25: {'question': 'Which statement about universities is most appropriate?', 'choices': {'A': 'It had no connection to learning.', 'B': 'It was created only for entertainment.', 'C': 'It contributed to the way knowledge is taught, stored, or accessed.', 'D': 'It made communication impossible.'}, 'answer': 'C'}, 26: {'question': 'Which option best describes abacus?', 'choices': {'A': 'supporting mathematical calculation', 'B': 'a type of sports equipment', 'C': 'a form of classroom decoration', 'D': 'a method for replacing all schools'}, 'answer': 'A'}, 27: {'question': 'Which period is most closely associated with abacus?', 'choices': {'A': 'Medieval Period', 'B': 'No period at all', 'C': 'Only the Stone Age', 'D': 'Only the future'}, 'answer': 'A'}, 28: {'question': 'What is abacus mainly connected with in educational technology?', 'choices': {'A': 'Eliminating learning', 'B': 'Removing teachers', 'C': 'supporting mathematical calculation', 'D': 'Stopping communication'}, 'answer': 'C'}, 29: {'question': 'Which statement about abacus is most appropriate?', 'choices': {'A': 'It was created only for entertainment.', 'B': 'It contributed to the way knowledge is taught, stored, or accessed.', 'C': 'It made communication impossible.', 'D': 'It had no connection to learning.'}, 'answer': 'B'}, 30: {'question': 'Which option best describes printing press?', 'choices': {'A': 'a method for replacing all schools', 'B': 'making reproduction of books faster', 'C': 'a form of classroom decoration', 'D': 'a type of sports equipment'}, 'answer': 'B'}, 31: {'question': 'Which period is most closely associated with printing press?', 'choices': {'A': 'Only the future', 'B': 'No period at all', 'C': 'Printing Revolution', 'D': 'Only the Stone Age'}, 'answer': 'C'}, 32: {'question': 'What is printing press mainly connected with in educational technology?', 'choices': {'A': 'Removing teachers', 'B': 'Eliminating learning', 'C': 'Stopping communication', 'D': 'making reproduction of books faster'}, 'answer': 'D'}, 33: {'question': 'Which statement about printing press is most appropriate?', 'choices': {'A': 'It made communication impossible.', 'B': 'It contributed to the way knowledge is taught, stored, or accessed.', 'C': 'It was created only for entertainment.', 'D': 'It had no connection to learning.'}, 'answer': 'B'}, 34: {'question': 'Which option best describes Johannes Gutenberg?', 'choices': {'A': 'a method for replacing all schools', 'B': 'being associated with movable-type printing in Europe', 'C': 'a type of sports equipment', 'D': 'a form of classroom decoration'}, 'answer': 'B'}, 35: {'question': 'Which period is most closely associated with Johannes Gutenberg?', 'choices': {'A': 'Only the Stone Age', 'B': 'Only the future', 'C': 'No period at all', 'D': 'Printing Revolution'}, 'answer': 'D'}, 36: {'question': 'What is Johannes Gutenberg mainly connected with in educational technology?', 'choices': {'A': 'Removing teachers', 'B': 'being associated with movable-type printing in Europe', 'C': 'Eliminating learning', 'D': 'Stopping communication'}, 'answer': 'B'}, 37: {'question': 'Which statement about Johannes Gutenberg is most appropriate?', 'choices': {'A': 'It was created only for entertainment.', 'B': 'It made communication impossible.', 'C': 'It contributed to the way knowledge is taught, stored, or accessed.', 'D': 'It had no connection to learning.'}, 'answer': 'C'}, 38: {'question': 'Which option best describes mass-produced books?', 'choices': {'A': 'a form of classroom decoration', 'B': 'a type of sports equipment', 'C': 'a method for replacing all schools', 'D': 'making written educational resources more widely available'}, 'answer': 'D'}, 39: {'question': 'Which period is most closely associated with mass-produced books?', 'choices': {'A': 'Only the Stone Age', 'B': 'No period at all', 'C': 'Printing Revolution', 'D': 'Only the future'}, 'answer': 'C'}, 40: {'question': 'What is mass-produced books mainly connected with in educational technology?', 'choices': {'A': 'Removing teachers', 'B': 'Stopping communication', 'C': 'Eliminating learning', 'D': 'making written educational resources more widely available'}, 'answer': 'D'}, 41: {'question': 'Which statement about mass-produced books is most appropriate?', 'choices': {'A': 'It contributed to the way knowledge is taught, stored, or accessed.', 'B': 'It was created only for entertainment.', 'C': 'It had no connection to learning.', 'D': 'It made communication impossible.'}, 'answer': 'A'}, 42: {'question': 'Which option best describes John Amos Comenius?', 'choices': {'A': 'promoting organized and illustrated learning', 'B': 'a method for replacing all schools', 'C': 'a form of classroom decoration', 'D': 'a type of sports equipment'}, 'answer': 'A'}, 43: {'question': 'Which period is most closely associated with John Amos Comenius?', 'choices': {'A': 'Only the Stone Age', 'B': 'No period at all', 'C': 'Only the future', 'D': 'Early Modern Period'}, 'answer': 'D'}, 44: {'question': 'What is John Amos Comenius mainly connected with in educational technology?', 'choices': {'A': 'promoting organized and illustrated learning', 'B': 'Stopping communication', 'C': 'Removing teachers', 'D': 'Eliminating learning'}, 'answer': 'A'}, 45: {'question': 'Which statement about John Amos Comenius is most appropriate?', 'choices': {'A': 'It had no connection to learning.', 'B': 'It contributed to the way knowledge is taught, stored, or accessed.', 'C': 'It made communication impossible.', 'D': 'It was created only for entertainment.'}, 'answer': 'B'}, 46: {'question': 'Which option best describes illustrations?', 'choices': {'A': 'helping learners understand ideas visually', 'B': 'a form of classroom decoration', 'C': 'a method for replacing all schools', 'D': 'a type of sports equipment'}, 'answer': 'A'}, 47: {'question': 'Which period is most closely associated with illustrations?', 'choices': {'A': 'Early Modern Period', 'B': 'Only the Stone Age', 'C': 'Only the future', 'D': 'No period at all'}, 'answer': 'A'}, 48: {'question': 'What is illustrations mainly connected with in educational technology?', 'choices': {'A': 'Removing teachers', 'B': 'Stopping communication', 'C': 'Eliminating learning', 'D': 'helping learners understand ideas visually'}, 'answer': 'D'}, 49: {'question': 'Which statement about illustrations is most appropriate?', 'choices': {'A': 'It made communication impossible.', 'B': 'It was created only for entertainment.', 'C': 'It had no connection to learning.', 'D': 'It contributed to the way knowledge is taught, stored, or accessed.'}, 'answer': 'D'}, 50: {'question': 'Which option best describes chalkboards?', 'choices': {'A': 'displaying information to a whole class', 'B': 'a type of sports equipment', 'C': 'a form of classroom decoration', 'D': 'a method for replacing all schools'}, 'answer': 'A'}, 51: {'question': 'Which period is most closely associated with chalkboards?', 'choices': {'A': '19th Century', 'B': 'Only the future', 'C': 'No period at all', 'D': 'Only the Stone Age'}, 'answer': 'A'}, 52: {'question': 'What is chalkboards mainly connected with in educational technology?', 'choices': {'A': 'Stopping communication', 'B': 'Eliminating learning', 'C': 'displaying information to a whole class', 'D': 'Removing teachers'}, 'answer': 'C'}, 53: {'question': 'Which statement about chalkboards is most appropriate?', 'choices': {'A': 'It contributed to the way knowledge is taught, stored, or accessed.', 'B': 'It had no connection to learning.', 'C': 'It was created only for entertainment.', 'D': 'It made communication impossible.'}, 'answer': 'A'}, 54: {'question': 'Which option best describes school slates?', 'choices': {'A': 'a method for replacing all schools', 'B': 'a form of classroom decoration', 'C': 'a type of sports equipment', 'D': 'allowing repeated writing practice with less paper'}, 'answer': 'D'}, 55: {'question': 'Which period is most closely associated with school slates?', 'choices': {'A': '19th Century', 'B': 'Only the Stone Age', 'C': 'Only the future', 'D': 'No period at all'}, 'answer': 'A'}, 56: {'question': 'What is school slates mainly connected with in educational technology?', 'choices': {'A': 'Eliminating learning', 'B': 'Removing teachers', 'C': 'Stopping communication', 'D': 'allowing repeated writing practice with less paper'}, 'answer': 'D'}, 57: {'question': 'Which statement about school slates is most appropriate?', 'choices': {'A': 'It made communication impossible.', 'B': 'It had no connection to learning.', 'C': 'It was created only for entertainment.', 'D': 'It contributed to the way knowledge is taught, stored, or accessed.'}, 'answer': 'D'}, 58: {'question': 'Which option best describes maps and globes?', 'choices': {'A': 'supporting geographical learning', 'B': 'a type of sports equipment', 'C': 'a form of classroom decoration', 'D': 'a method for replacing all schools'}, 'answer': 'A'}, 59: {'question': 'Which period is most closely associated with maps and globes?', 'choices': {'A': '19th Century', 'B': 'No period at all', 'C': 'Only the future', 'D': 'Only the Stone Age'}, 'answer': 'A'}, 60: {'question': 'What is maps and globes mainly connected with in educational technology?', 'choices': {'A': 'Eliminating learning', 'B': 'Stopping communication', 'C': 'supporting geographical learning', 'D': 'Removing teachers'}, 'answer': 'C'}, 61: {'question': 'Which statement about maps and globes is most appropriate?', 'choices': {'A': 'It had no connection to learning.', 'B': 'It contributed to the way knowledge is taught, stored, or accessed.', 'C': 'It was created only for entertainment.', 'D': 'It made communication impossible.'}, 'answer': 'B'}, 62: {'question': 'Which option best describes educational films?', 'choices': {'A': 'a type of sports equipment', 'B': 'a method for replacing all schools', 'C': 'providing visual learning experiences', 'D': 'a form of classroom decoration'}, 'answer': 'C'}, 63: {'question': 'Which period is most closely associated with educational films?', 'choices': {'A': 'Only the Stone Age', 'B': '20th Century', 'C': 'No period at all', 'D': 'Only the future'}, 'answer': 'B'}, 64: {'question': 'What is educational films mainly connected with in educational technology?', 'choices': {'A': 'Eliminating learning', 'B': 'providing visual learning experiences', 'C': 'Removing teachers', 'D': 'Stopping communication'}, 'answer': 'B'}, 65: {'question': 'Which statement about educational films is most appropriate?', 'choices': {'A': 'It made communication impossible.', 'B': 'It was created only for entertainment.', 'C': 'It contributed to the way knowledge is taught, stored, or accessed.', 'D': 'It had no connection to learning.'}, 'answer': 'C'}, 66: {'question': 'Which option best describes radio?', 'choices': {'A': 'a form of classroom decoration', 'B': 'broadcasting lessons beyond the classroom', 'C': 'a method for replacing all schools', 'D': 'a type of sports equipment'}, 'answer': 'B'}, 67: {'question': 'Which period is most closely associated with radio?', 'choices': {'A': '20th Century', 'B': 'Only the future', 'C': 'No period at all', 'D': 'Only the Stone Age'}, 'answer': 'A'}, 68: {'question': 'What is radio mainly connected with in educational technology?', 'choices': {'A': 'Eliminating learning', 'B': 'Stopping communication', 'C': 'Removing teachers', 'D': 'broadcasting lessons beyond the classroom'}, 'answer': 'D'}, 69: {'question': 'Which statement about radio is most appropriate?', 'choices': {'A': 'It had no connection to learning.', 'B': 'It made communication impossible.', 'C': 'It contributed to the way knowledge is taught, stored, or accessed.', 'D': 'It was created only for entertainment.'}, 'answer': 'C'}, 70: {'question': 'Which option best describes television?', 'choices': {'A': 'a method for replacing all schools', 'B': 'a form of classroom decoration', 'C': 'delivering educational programs to large audiences', 'D': 'a type of sports equipment'}, 'answer': 'C'}, 71: {'question': 'Which period is most closely associated with television?', 'choices': {'A': '20th Century', 'B': 'No period at all', 'C': 'Only the Stone Age', 'D': 'Only the future'}, 'answer': 'A'}, 72: {'question': 'What is television mainly connected with in educational technology?', 'choices': {'A': 'Stopping communication', 'B': 'Removing teachers', 'C': 'Eliminating learning', 'D': 'delivering educational programs to large audiences'}, 'answer': 'D'}, 73: {'question': 'Which statement about television is most appropriate?', 'choices': {'A': 'It made communication impossible.', 'B': 'It had no connection to learning.', 'C': 'It was created only for entertainment.', 'D': 'It contributed to the way knowledge is taught, stored, or accessed.'}, 'answer': 'D'}, 74: {'question': 'Which option best describes computers?', 'choices': {'A': 'a method for replacing all schools', 'B': 'a type of sports equipment', 'C': 'a form of classroom decoration', 'D': 'supporting interactive digital learning'}, 'answer': 'D'}, 75: {'question': 'Which period is most closely associated with computers?', 'choices': {'A': 'Only the future', 'B': 'Only the Stone Age', 'C': 'Computer Era', 'D': 'No period at all'}, 'answer': 'C'}, 76: {'question': 'What is computers mainly connected with in educational technology?', 'choices': {'A': 'Eliminating learning', 'B': 'Stopping communication', 'C': 'Removing teachers', 'D': 'supporting interactive digital learning'}, 'answer': 'D'}, 77: {'question': 'Which statement about computers is most appropriate?', 'choices': {'A': 'It was created only for entertainment.', 'B': 'It made communication impossible.', 'C': 'It had no connection to learning.', 'D': 'It contributed to the way knowledge is taught, stored, or accessed.'}, 'answer': 'D'}, 78: {'question': 'Which option best describes CAI?', 'choices': {'A': 'a method for replacing all schools', 'B': 'providing computer-based exercises and feedback', 'C': 'a type of sports equipment', 'D': 'a form of classroom decoration'}, 'answer': 'B'}, 79: {'question': 'Which period is most closely associated with CAI?', 'choices': {'A': 'Computer Era', 'B': 'Only the future', 'C': 'No period at all', 'D': 'Only the Stone Age'}, 'answer': 'A'}, 80: {'question': 'What is CAI mainly connected with in educational technology?', 'choices': {'A': 'Stopping communication', 'B': 'Removing teachers', 'C': 'Eliminating learning', 'D': 'providing computer-based exercises and feedback'}, 'answer': 'D'}, 81: {'question': 'Which statement about CAI is most appropriate?', 'choices': {'A': 'It made communication impossible.', 'B': 'It contributed to the way knowledge is taught, stored, or accessed.', 'C': 'It was created only for entertainment.', 'D': 'It had no connection to learning.'}, 'answer': 'B'}, 82: {'question': 'Which option best describes PLATO?', 'choices': {'A': 'a type of sports equipment', 'B': 'a method for replacing all schools', 'C': 'a form of classroom decoration', 'D': 'demonstrating networked computer-based learning'}, 'answer': 'D'}, 83: {'question': 'Which period is most closely associated with PLATO?', 'choices': {'A': 'Only the Stone Age', 'B': 'Only the future', 'C': 'Computer Era', 'D': 'No period at all'}, 'answer': 'C'}, 84: {'question': 'What is PLATO mainly connected with in educational technology?', 'choices': {'A': 'Removing teachers', 'B': 'Stopping communication', 'C': 'Eliminating learning', 'D': 'demonstrating networked computer-based learning'}, 'answer': 'D'}, 85: {'question': 'Which statement about PLATO is most appropriate?', 'choices': {'A': 'It was created only for entertainment.', 'B': 'It made communication impossible.', 'C': 'It contributed to the way knowledge is taught, stored, or accessed.', 'D': 'It had no connection to learning.'}, 'answer': 'C'}, 86: {'question': 'Which option best describes personal computers?', 'choices': {'A': 'a type of sports equipment', 'B': 'a form of classroom decoration', 'C': 'a method for replacing all schools', 'D': 'bringing computing tools closer to individual learners'}, 'answer': 'D'}, 87: {'question': 'Which period is most closely associated with personal computers?', 'choices': {'A': 'No period at all', 'B': 'Only the Stone Age', 'C': '1980s–1990s', 'D': 'Only the future'}, 'answer': 'C'}, 88: {'question': 'What is personal computers mainly connected with in educational technology?', 'choices': {'A': 'Eliminating learning', 'B': 'Stopping communication', 'C': 'Removing teachers', 'D': 'bringing computing tools closer to individual learners'}, 'answer': 'D'}, 89: {'question': 'Which statement about personal computers is most appropriate?', 'choices': {'A': 'It made communication impossible.', 'B': 'It had no connection to learning.', 'C': 'It was created only for entertainment.', 'D': 'It contributed to the way knowledge is taught, stored, or accessed.'}, 'answer': 'D'}, 90: {'question': 'Which option best describes World Wide Web?', 'choices': {'A': 'a method for replacing all schools', 'B': 'a form of classroom decoration', 'C': 'a type of sports equipment', 'D': 'making linked online information widely accessible'}, 'answer': 'D'}, 91: {'question': 'Which period is most closely associated with World Wide Web?', 'choices': {'A': '1990s', 'B': 'No period at all', 'C': 'Only the future', 'D': 'Only the Stone Age'}, 'answer': 'A'}, 92: {'question': 'What is World Wide Web mainly connected with in educational technology?', 'choices': {'A': 'Eliminating learning', 'B': 'making linked online information widely accessible', 'C': 'Stopping communication', 'D': 'Removing teachers'}, 'answer': 'B'}, 93: {'question': 'Which statement about World Wide Web is most appropriate?', 'choices': {'A': 'It made communication impossible.', 'B': 'It had no connection to learning.', 'C': 'It was created only for entertainment.', 'D': 'It contributed to the way knowledge is taught, stored, or accessed.'}, 'answer': 'D'}, 94: {'question': 'Which option best describes broadband Internet?', 'choices': {'A': 'a form of classroom decoration', 'B': 'making online learning more practical', 'C': 'a method for replacing all schools', 'D': 'a type of sports equipment'}, 'answer': 'B'}, 95: {'question': 'Which period is most closely associated with broadband Internet?', 'choices': {'A': 'No period at all', 'B': 'Only the future', 'C': 'Only the Stone Age', 'D': '2000s'}, 'answer': 'D'}, 96: {'question': 'What is broadband Internet mainly connected with in educational technology?', 'choices': {'A': 'Eliminating learning', 'B': 'Removing teachers', 'C': 'making online learning more practical', 'D': 'Stopping communication'}, 'answer': 'C'}, 97: {'question': 'Which statement about broadband Internet is most appropriate?', 'choices': {'A': 'It made communication impossible.', 'B': 'It was created only for entertainment.', 'C': 'It had no connection to learning.', 'D': 'It contributed to the way knowledge is taught, stored, or accessed.'}, 'answer': 'D'}, 98: {'question': 'Which option best describes LMS?', 'choices': {'A': 'a method for replacing all schools', 'B': 'a type of sports equipment', 'C': 'organizing materials, assignments, and activities', 'D': 'a form of classroom decoration'}, 'answer': 'C'}, 99: {'question': 'Which period is most closely associated with LMS?', 'choices': {'A': 'No period at all', 'B': 'Only the future', 'C': '2000s', 'D': 'Only the Stone Age'}, 'answer': 'C'}, 100: {'question': 'What is LMS mainly connected with in educational technology?', 'choices': {'A': 'Removing teachers', 'B': 'Eliminating learning', 'C': 'organizing materials, assignments, and activities', 'D': 'Stopping communication'}, 'answer': 'C'}}, 'AVERAGE': {1: {'question': 'Why can oral teaching be important when studying the evolution of educational technology?', 'choices': {'A': 'It eliminated the need for knowledge.', 'B': 'It prevented communication.', 'C': 'Writing made knowledge less dependent on memory alone.', 'D': 'It was unrelated to education.'}, 'answer': 'C'}, 2: {'question': 'What relationship is most accurate between writing systems and manuscripts?', 'choices': {'A': 'They have no educational relationship.', 'B': 'The second replaced learning entirely.', 'C': 'Written records could be copied and preserved in manuscripts.', 'D': 'They were both ancient writing surfaces.'}, 'answer': 'C'}, 3: {'question': 'Which outcome best illustrates the educational impact of manuscripts?', 'choices': {'A': 'Teachers could no longer teach.', 'B': 'All printed materials disappeared.', 'C': 'Printing greatly increased the speed and scale of reproduction.', 'D': 'Students lost access to information.'}, 'answer': 'C'}, 4: {'question': 'A school wants to use printing press effectively. Which idea best fits its educational purpose?', 'choices': {'A': 'Use it without any learning goal.', 'B': 'More accessible printed material supported wider reading.', 'C': 'Use it only as decoration.', 'D': 'Use it to prevent collaboration.'}, 'answer': 'B'}, 5: {'question': 'Why can Comenius be important when studying the evolution of educational technology?', 'choices': {'A': 'It was unrelated to education.', 'B': 'It eliminated the need for knowledge.', 'C': 'Illustrations could make concepts easier to understand.', 'D': 'It prevented communication.'}, 'answer': 'C'}, 6: {'question': 'What relationship is most accurate between chalkboards and mass education?', 'choices': {'A': 'They were both ancient writing surfaces.', 'B': 'The second replaced learning entirely.', 'C': 'A board allowed one teacher to display information to many students.', 'D': 'They have no educational relationship.'}, 'answer': 'C'}, 7: {'question': 'Which outcome best illustrates the educational impact of radio?', 'choices': {'A': 'All printed materials disappeared.', 'B': 'Broadcasts could reach learners outside a classroom.', 'C': 'Students lost access to information.', 'D': 'Teachers could no longer teach.'}, 'answer': 'B'}, 8: {'question': 'A school wants to use television effectively. Which idea best fits its educational purpose?', 'choices': {'A': 'Television could deliver visual lessons to large audiences.', 'B': 'Use it only as decoration.', 'C': 'Use it to prevent collaboration.', 'D': 'Use it without any learning goal.'}, 'answer': 'A'}, 9: {'question': 'Why can computers be important when studying the evolution of educational technology?', 'choices': {'A': 'It prevented communication.', 'B': 'It eliminated the need for knowledge.', 'C': 'Computers could present exercises and immediate feedback.', 'D': 'It was unrelated to education.'}, 'answer': 'C'}, 10: {'question': 'What relationship is most accurate between PLATO and networked learning?', 'choices': {'A': 'They were both ancient writing surfaces.', 'B': 'They have no educational relationship.', 'C': 'PLATO demonstrated possibilities for connected computer learning.', 'D': 'The second replaced learning entirely.'}, 'answer': 'C'}, 11: {'question': 'Which outcome best illustrates the educational impact of personal computers?', 'choices': {'A': 'Individual computers made software-based practice more accessible.', 'B': 'All printed materials disappeared.', 'C': 'Teachers could no longer teach.', 'D': 'Students lost access to information.'}, 'answer': 'A'}, 12: {'question': 'A school wants to use World Wide Web effectively. Which idea best fits its educational purpose?', 'choices': {'A': 'Use it only as decoration.', 'B': 'The Web expanded access to linked information.', 'C': 'Use it without any learning goal.', 'D': 'Use it to prevent collaboration.'}, 'answer': 'B'}, 13: {'question': 'Why can broadband Internet be important when studying the evolution of educational technology?', 'choices': {'A': 'It prevented communication.', 'B': 'Faster connections made multimedia learning more practical.', 'C': 'It eliminated the need for knowledge.', 'D': 'It was unrelated to education.'}, 'answer': 'B'}, 14: {'question': 'What relationship is most accurate between LMS and assignment management?', 'choices': {'A': 'The second replaced learning entirely.', 'B': 'They have no educational relationship.', 'C': 'An LMS can distribute materials and collect work.', 'D': 'They were both ancient writing surfaces.'}, 'answer': 'C'}, 15: {'question': 'Which outcome best illustrates the educational impact of cloud computing?', 'choices': {'A': 'Teachers could no longer teach.', 'B': 'All printed materials disappeared.', 'C': 'Cloud services can make files available from multiple devices.', 'D': 'Students lost access to information.'}, 'answer': 'C'}, 16: {'question': 'A school wants to use MOOCs effectively. Which idea best fits its educational purpose?', 'choices': {'A': 'Use it only as decoration.', 'B': 'MOOCs can offer courses to learners around the world.', 'C': 'Use it without any learning goal.', 'D': 'Use it to prevent collaboration.'}, 'answer': 'B'}, 17: {'question': 'Why can digital collaboration be important when studying the evolution of educational technology?', 'choices': {'A': 'Collaboration tools allow groups to work while apart.', 'B': 'It was unrelated to education.', 'C': 'It eliminated the need for knowledge.', 'D': 'It prevented communication.'}, 'answer': 'A'}, 18: {'question': 'What relationship is most accurate between video conferencing and synchronous learning?', 'choices': {'A': 'The second replaced learning entirely.', 'B': 'They were both ancient writing surfaces.', 'C': 'Live video classes allow participants to interact at the same time.', 'D': 'They have no educational relationship.'}, 'answer': 'C'}, 19: {'question': 'Which outcome best illustrates the educational impact of AI?', 'choices': {'A': 'Teachers could no longer teach.', 'B': 'AI systems can assist with feedback and individualized activities.', 'C': 'Students lost access to information.', 'D': 'All printed materials disappeared.'}, 'answer': 'B'}, 20: {'question': 'A school wants to use VR effectively. Which idea best fits its educational purpose?', 'choices': {'A': 'Use it only as decoration.', 'B': 'Use it without any learning goal.', 'C': 'Use it to prevent collaboration.', 'D': 'VR can place learners inside simulated environments.'}, 'answer': 'D'}, 21: {'question': 'Why can AR be important when studying the evolution of educational technology?', 'choices': {'A': 'It eliminated the need for knowledge.', 'B': 'AR can overlay digital information onto the physical world.', 'C': 'It was unrelated to education.', 'D': 'It prevented communication.'}, 'answer': 'B'}, 22: {'question': 'What relationship is most accurate between adaptive learning and learner performance?', 'choices': {'A': 'Adaptive systems can change activities according to performance.', 'B': 'They have no educational relationship.', 'C': 'The second replaced learning entirely.', 'D': 'They were both ancient writing surfaces.'}, 'answer': 'A'}, 23: {'question': 'Which outcome best illustrates the educational impact of learning analytics?', 'choices': {'A': 'Analytics can help educators interpret learning data.', 'B': 'All printed materials disappeared.', 'C': 'Teachers could no longer teach.', 'D': 'Students lost access to information.'}, 'answer': 'A'}, 24: {'question': 'A school wants to use digital credentials effectively. Which idea best fits its educational purpose?', 'choices': {'A': 'Use it to prevent collaboration.', 'B': 'Digital credentials can document skills or achievements.', 'C': 'Use it only as decoration.', 'D': 'Use it without any learning goal.'}, 'answer': 'B'}, 25: {'question': 'Why can oral teaching be important when studying the evolution of educational technology?', 'choices': {'A': 'It eliminated the need for knowledge.', 'B': 'It was unrelated to education.', 'C': 'Writing made knowledge less dependent on memory alone.', 'D': 'It prevented communication.'}, 'answer': 'C'}, 26: {'question': 'What relationship is most accurate between writing systems and manuscripts?', 'choices': {'A': 'Written records could be copied and preserved in manuscripts.', 'B': 'The second replaced learning entirely.', 'C': 'They were both ancient writing surfaces.', 'D': 'They have no educational relationship.'}, 'answer': 'A'}, 27: {'question': 'Which outcome best illustrates the educational impact of manuscripts?', 'choices': {'A': 'Printing greatly increased the speed and scale of reproduction.', 'B': 'All printed materials disappeared.', 'C': 'Teachers could no longer teach.', 'D': 'Students lost access to information.'}, 'answer': 'A'}, 28: {'question': 'A school wants to use printing press effectively. Which idea best fits its educational purpose?', 'choices': {'A': 'Use it without any learning goal.', 'B': 'Use it to prevent collaboration.', 'C': 'More accessible printed material supported wider reading.', 'D': 'Use it only as decoration.'}, 'answer': 'C'}, 29: {'question': 'Why can Comenius be important when studying the evolution of educational technology?', 'choices': {'A': 'It was unrelated to education.', 'B': 'Illustrations could make concepts easier to understand.', 'C': 'It prevented communication.', 'D': 'It eliminated the need for knowledge.'}, 'answer': 'B'}, 30: {'question': 'What relationship is most accurate between chalkboards and mass education?', 'choices': {'A': 'They have no educational relationship.', 'B': 'A board allowed one teacher to display information to many students.', 'C': 'They were both ancient writing surfaces.', 'D': 'The second replaced learning entirely.'}, 'answer': 'B'}, 31: {'question': 'Which outcome best illustrates the educational impact of radio?', 'choices': {'A': 'Students lost access to information.', 'B': 'All printed materials disappeared.', 'C': 'Broadcasts could reach learners outside a classroom.', 'D': 'Teachers could no longer teach.'}, 'answer': 'C'}, 32: {'question': 'A school wants to use television effectively. Which idea best fits its educational purpose?', 'choices': {'A': 'Use it to prevent collaboration.', 'B': 'Use it without any learning goal.', 'C': 'Use it only as decoration.', 'D': 'Television could deliver visual lessons to large audiences.'}, 'answer': 'D'}, 33: {'question': 'Why can computers be important when studying the evolution of educational technology?', 'choices': {'A': 'It prevented communication.', 'B': 'Computers could present exercises and immediate feedback.', 'C': 'It was unrelated to education.', 'D': 'It eliminated the need for knowledge.'}, 'answer': 'B'}, 34: {'question': 'What relationship is most accurate between PLATO and networked learning?', 'choices': {'A': 'They have no educational relationship.', 'B': 'PLATO demonstrated possibilities for connected computer learning.', 'C': 'The second replaced learning entirely.', 'D': 'They were both ancient writing surfaces.'}, 'answer': 'B'}, 35: {'question': 'Which outcome best illustrates the educational impact of personal computers?', 'choices': {'A': 'Teachers could no longer teach.', 'B': 'Students lost access to information.', 'C': 'All printed materials disappeared.', 'D': 'Individual computers made software-based practice more accessible.'}, 'answer': 'D'}, 36: {'question': 'A school wants to use World Wide Web effectively. Which idea best fits its educational purpose?', 'choices': {'A': 'Use it to prevent collaboration.', 'B': 'The Web expanded access to linked information.', 'C': 'Use it without any learning goal.', 'D': 'Use it only as decoration.'}, 'answer': 'B'}, 37: {'question': 'Why can broadband Internet be important when studying the evolution of educational technology?', 'choices': {'A': 'It was unrelated to education.', 'B': 'It prevented communication.', 'C': 'Faster connections made multimedia learning more practical.', 'D': 'It eliminated the need for knowledge.'}, 'answer': 'C'}, 38: {'question': 'What relationship is most accurate between LMS and assignment management?', 'choices': {'A': 'They were both ancient writing surfaces.', 'B': 'The second replaced learning entirely.', 'C': 'They have no educational relationship.', 'D': 'An LMS can distribute materials and collect work.'}, 'answer': 'D'}, 39: {'question': 'Which outcome best illustrates the educational impact of cloud computing?', 'choices': {'A': 'Teachers could no longer teach.', 'B': 'All printed materials disappeared.', 'C': 'Cloud services can make files available from multiple devices.', 'D': 'Students lost access to information.'}, 'answer': 'C'}, 40: {'question': 'A school wants to use MOOCs effectively. Which idea best fits its educational purpose?', 'choices': {'A': 'Use it to prevent collaboration.', 'B': 'Use it only as decoration.', 'C': 'Use it without any learning goal.', 'D': 'MOOCs can offer courses to learners around the world.'}, 'answer': 'D'}, 41: {'question': 'Why can digital collaboration be important when studying the evolution of educational technology?', 'choices': {'A': 'Collaboration tools allow groups to work while apart.', 'B': 'It was unrelated to education.', 'C': 'It eliminated the need for knowledge.', 'D': 'It prevented communication.'}, 'answer': 'A'}, 42: {'question': 'What relationship is most accurate between video conferencing and synchronous learning?', 'choices': {'A': 'Live video classes allow participants to interact at the same time.', 'B': 'They have no educational relationship.', 'C': 'They were both ancient writing surfaces.', 'D': 'The second replaced learning entirely.'}, 'answer': 'A'}, 43: {'question': 'Which outcome best illustrates the educational impact of AI?', 'choices': {'A': 'Teachers could no longer teach.', 'B': 'All printed materials disappeared.', 'C': 'Students lost access to information.', 'D': 'AI systems can assist with feedback and individualized activities.'}, 'answer': 'D'}, 44: {'question': 'A school wants to use VR effectively. Which idea best fits its educational purpose?', 'choices': {'A': 'VR can place learners inside simulated environments.', 'B': 'Use it only as decoration.', 'C': 'Use it to prevent collaboration.', 'D': 'Use it without any learning goal.'}, 'answer': 'A'}, 45: {'question': 'Why can AR be important when studying the evolution of educational technology?', 'choices': {'A': 'It eliminated the need for knowledge.', 'B': 'AR can overlay digital information onto the physical world.', 'C': 'It prevented communication.', 'D': 'It was unrelated to education.'}, 'answer': 'B'}, 46: {'question': 'What relationship is most accurate between adaptive learning and learner performance?', 'choices': {'A': 'Adaptive systems can change activities according to performance.', 'B': 'They were both ancient writing surfaces.', 'C': 'They have no educational relationship.', 'D': 'The second replaced learning entirely.'}, 'answer': 'A'}, 47: {'question': 'Which outcome best illustrates the educational impact of learning analytics?', 'choices': {'A': 'Analytics can help educators interpret learning data.', 'B': 'Teachers could no longer teach.', 'C': 'Students lost access to information.', 'D': 'All printed materials disappeared.'}, 'answer': 'A'}, 48: {'question': 'A school wants to use digital credentials effectively. Which idea best fits its educational purpose?', 'choices': {'A': 'Use it to prevent collaboration.', 'B': 'Use it only as decoration.', 'C': 'Use it without any learning goal.', 'D': 'Digital credentials can document skills or achievements.'}, 'answer': 'D'}, 49: {'question': 'Why can oral teaching be important when studying the evolution of educational technology?', 'choices': {'A': 'It prevented communication.', 'B': 'It was unrelated to education.', 'C': 'It eliminated the need for knowledge.', 'D': 'Writing made knowledge less dependent on memory alone.'}, 'answer': 'D'}, 50: {'question': 'What relationship is most accurate between writing systems and manuscripts?', 'choices': {'A': 'Written records could be copied and preserved in manuscripts.', 'B': 'The second replaced learning entirely.', 'C': 'They were both ancient writing surfaces.', 'D': 'They have no educational relationship.'}, 'answer': 'A'}, 51: {'question': 'Which outcome best illustrates the educational impact of manuscripts?', 'choices': {'A': 'Printing greatly increased the speed and scale of reproduction.', 'B': 'Students lost access to information.', 'C': 'All printed materials disappeared.', 'D': 'Teachers could no longer teach.'}, 'answer': 'A'}, 52: {'question': 'A school wants to use printing press effectively. Which idea best fits its educational purpose?', 'choices': {'A': 'Use it only as decoration.', 'B': 'Use it without any learning goal.', 'C': 'More accessible printed material supported wider reading.', 'D': 'Use it to prevent collaboration.'}, 'answer': 'C'}, 53: {'question': 'Why can Comenius be important when studying the evolution of educational technology?', 'choices': {'A': 'Illustrations could make concepts easier to understand.', 'B': 'It eliminated the need for knowledge.', 'C': 'It was unrelated to education.', 'D': 'It prevented communication.'}, 'answer': 'A'}, 54: {'question': 'What relationship is most accurate between chalkboards and mass education?', 'choices': {'A': 'They have no educational relationship.', 'B': 'They were both ancient writing surfaces.', 'C': 'The second replaced learning entirely.', 'D': 'A board allowed one teacher to display information to many students.'}, 'answer': 'D'}, 55: {'question': 'Which outcome best illustrates the educational impact of radio?', 'choices': {'A': 'Broadcasts could reach learners outside a classroom.', 'B': 'Teachers could no longer teach.', 'C': 'Students lost access to information.', 'D': 'All printed materials disappeared.'}, 'answer': 'A'}, 56: {'question': 'A school wants to use television effectively. Which idea best fits its educational purpose?', 'choices': {'A': 'Use it without any learning goal.', 'B': 'Use it to prevent collaboration.', 'C': 'Use it only as decoration.', 'D': 'Television could deliver visual lessons to large audiences.'}, 'answer': 'D'}, 57: {'question': 'Why can computers be important when studying the evolution of educational technology?', 'choices': {'A': 'It prevented communication.', 'B': 'It eliminated the need for knowledge.', 'C': 'It was unrelated to education.', 'D': 'Computers could present exercises and immediate feedback.'}, 'answer': 'D'}, 58: {'question': 'What relationship is most accurate between PLATO and networked learning?', 'choices': {'A': 'PLATO demonstrated possibilities for connected computer learning.', 'B': 'The second replaced learning entirely.', 'C': 'They were both ancient writing surfaces.', 'D': 'They have no educational relationship.'}, 'answer': 'A'}, 59: {'question': 'Which outcome best illustrates the educational impact of personal computers?', 'choices': {'A': 'Individual computers made software-based practice more accessible.', 'B': 'All printed materials disappeared.', 'C': 'Students lost access to information.', 'D': 'Teachers could no longer teach.'}, 'answer': 'A'}, 60: {'question': 'A school wants to use World Wide Web effectively. Which idea best fits its educational purpose?', 'choices': {'A': 'Use it without any learning goal.', 'B': 'Use it only as decoration.', 'C': 'The Web expanded access to linked information.', 'D': 'Use it to prevent collaboration.'}, 'answer': 'C'}, 61: {'question': 'Why can broadband Internet be important when studying the evolution of educational technology?', 'choices': {'A': 'It eliminated the need for knowledge.', 'B': 'Faster connections made multimedia learning more practical.', 'C': 'It was unrelated to education.', 'D': 'It prevented communication.'}, 'answer': 'B'}, 62: {'question': 'What relationship is most accurate between LMS and assignment management?', 'choices': {'A': 'The second replaced learning entirely.', 'B': 'They have no educational relationship.', 'C': 'An LMS can distribute materials and collect work.', 'D': 'They were both ancient writing surfaces.'}, 'answer': 'C'}, 63: {'question': 'Which outcome best illustrates the educational impact of cloud computing?', 'choices': {'A': 'Teachers could no longer teach.', 'B': 'Cloud services can make files available from multiple devices.', 'C': 'All printed materials disappeared.', 'D': 'Students lost access to information.'}, 'answer': 'B'}, 64: {'question': 'A school wants to use MOOCs effectively. Which idea best fits its educational purpose?', 'choices': {'A': 'Use it without any learning goal.', 'B': 'MOOCs can offer courses to learners around the world.', 'C': 'Use it to prevent collaboration.', 'D': 'Use it only as decoration.'}, 'answer': 'B'}, 65: {'question': 'Why can digital collaboration be important when studying the evolution of educational technology?', 'choices': {'A': 'It prevented communication.', 'B': 'It was unrelated to education.', 'C': 'Collaboration tools allow groups to work while apart.', 'D': 'It eliminated the need for knowledge.'}, 'answer': 'C'}, 66: {'question': 'What relationship is most accurate between video conferencing and synchronous learning?', 'choices': {'A': 'They were both ancient writing surfaces.', 'B': 'Live video classes allow participants to interact at the same time.', 'C': 'They have no educational relationship.', 'D': 'The second replaced learning entirely.'}, 'answer': 'B'}, 67: {'question': 'Which outcome best illustrates the educational impact of AI?', 'choices': {'A': 'AI systems can assist with feedback and individualized activities.', 'B': 'Students lost access to information.', 'C': 'All printed materials disappeared.', 'D': 'Teachers could no longer teach.'}, 'answer': 'A'}, 68: {'question': 'A school wants to use VR effectively. Which idea best fits its educational purpose?', 'choices': {'A': 'Use it without any learning goal.', 'B': 'Use it only as decoration.', 'C': 'Use it to prevent collaboration.', 'D': 'VR can place learners inside simulated environments.'}, 'answer': 'D'}, 69: {'question': 'Why can AR be important when studying the evolution of educational technology?', 'choices': {'A': 'It eliminated the need for knowledge.', 'B': 'It prevented communication.', 'C': 'AR can overlay digital information onto the physical world.', 'D': 'It was unrelated to education.'}, 'answer': 'C'}, 70: {'question': 'What relationship is most accurate between adaptive learning and learner performance?', 'choices': {'A': 'They have no educational relationship.', 'B': 'They were both ancient writing surfaces.', 'C': 'Adaptive systems can change activities according to performance.', 'D': 'The second replaced learning entirely.'}, 'answer': 'C'}, 71: {'question': 'Which outcome best illustrates the educational impact of learning analytics?', 'choices': {'A': 'Analytics can help educators interpret learning data.', 'B': 'All printed materials disappeared.', 'C': 'Teachers could no longer teach.', 'D': 'Students lost access to information.'}, 'answer': 'A'}, 72: {'question': 'A school wants to use digital credentials effectively. Which idea best fits its educational purpose?', 'choices': {'A': 'Use it only as decoration.', 'B': 'Use it to prevent collaboration.', 'C': 'Use it without any learning goal.', 'D': 'Digital credentials can document skills or achievements.'}, 'answer': 'D'}, 73: {'question': 'Why can oral teaching be important when studying the evolution of educational technology?', 'choices': {'A': 'It prevented communication.', 'B': 'It eliminated the need for knowledge.', 'C': 'It was unrelated to education.', 'D': 'Writing made knowledge less dependent on memory alone.'}, 'answer': 'D'}, 74: {'question': 'What relationship is most accurate between writing systems and manuscripts?', 'choices': {'A': 'They have no educational relationship.', 'B': 'The second replaced learning entirely.', 'C': 'They were both ancient writing surfaces.', 'D': 'Written records could be copied and preserved in manuscripts.'}, 'answer': 'D'}, 75: {'question': 'Which outcome best illustrates the educational impact of manuscripts?', 'choices': {'A': 'Students lost access to information.', 'B': 'Teachers could no longer teach.', 'C': 'Printing greatly increased the speed and scale of reproduction.', 'D': 'All printed materials disappeared.'}, 'answer': 'C'}, 76: {'question': 'A school wants to use printing press effectively. Which idea best fits its educational purpose?', 'choices': {'A': 'Use it without any learning goal.', 'B': 'Use it only as decoration.', 'C': 'Use it to prevent collaboration.', 'D': 'More accessible printed material supported wider reading.'}, 'answer': 'D'}, 77: {'question': 'Why can Comenius be important when studying the evolution of educational technology?', 'choices': {'A': 'It was unrelated to education.', 'B': 'It prevented communication.', 'C': 'It eliminated the need for knowledge.', 'D': 'Illustrations could make concepts easier to understand.'}, 'answer': 'D'}, 78: {'question': 'What relationship is most accurate between chalkboards and mass education?', 'choices': {'A': 'They have no educational relationship.', 'B': 'A board allowed one teacher to display information to many students.', 'C': 'The second replaced learning entirely.', 'D': 'They were both ancient writing surfaces.'}, 'answer': 'B'}, 79: {'question': 'Which outcome best illustrates the educational impact of radio?', 'choices': {'A': 'Broadcasts could reach learners outside a classroom.', 'B': 'Students lost access to information.', 'C': 'All printed materials disappeared.', 'D': 'Teachers could no longer teach.'}, 'answer': 'A'}, 80: {'question': 'A school wants to use television effectively. Which idea best fits its educational purpose?', 'choices': {'A': 'Use it only as decoration.', 'B': 'Use it to prevent collaboration.', 'C': 'Use it without any learning goal.', 'D': 'Television could deliver visual lessons to large audiences.'}, 'answer': 'D'}, 81: {'question': 'Why can computers be important when studying the evolution of educational technology?', 'choices': {'A': 'It prevented communication.', 'B': 'Computers could present exercises and immediate feedback.', 'C': 'It was unrelated to education.', 'D': 'It eliminated the need for knowledge.'}, 'answer': 'B'}, 82: {'question': 'What relationship is most accurate between PLATO and networked learning?', 'choices': {'A': 'The second replaced learning entirely.', 'B': 'They have no educational relationship.', 'C': 'They were both ancient writing surfaces.', 'D': 'PLATO demonstrated possibilities for connected computer learning.'}, 'answer': 'D'}, 83: {'question': 'Which outcome best illustrates the educational impact of personal computers?', 'choices': {'A': 'Teachers could no longer teach.', 'B': 'Students lost access to information.', 'C': 'Individual computers made software-based practice more accessible.', 'D': 'All printed materials disappeared.'}, 'answer': 'C'}, 84: {'question': 'A school wants to use World Wide Web effectively. Which idea best fits its educational purpose?', 'choices': {'A': 'Use it to prevent collaboration.', 'B': 'Use it only as decoration.', 'C': 'Use it without any learning goal.', 'D': 'The Web expanded access to linked information.'}, 'answer': 'D'}, 85: {'question': 'Why can broadband Internet be important when studying the evolution of educational technology?', 'choices': {'A': 'It was unrelated to education.', 'B': 'It prevented communication.', 'C': 'Faster connections made multimedia learning more practical.', 'D': 'It eliminated the need for knowledge.'}, 'answer': 'C'}, 86: {'question': 'What relationship is most accurate between LMS and assignment management?', 'choices': {'A': 'The second replaced learning entirely.', 'B': 'They were both ancient writing surfaces.', 'C': 'They have no educational relationship.', 'D': 'An LMS can distribute materials and collect work.'}, 'answer': 'D'}, 87: {'question': 'Which outcome best illustrates the educational impact of cloud computing?', 'choices': {'A': 'All printed materials disappeared.', 'B': 'Teachers could no longer teach.', 'C': 'Cloud services can make files available from multiple devices.', 'D': 'Students lost access to information.'}, 'answer': 'C'}, 88: {'question': 'A school wants to use MOOCs effectively. Which idea best fits its educational purpose?', 'choices': {'A': 'Use it without any learning goal.', 'B': 'Use it only as decoration.', 'C': 'Use it to prevent collaboration.', 'D': 'MOOCs can offer courses to learners around the world.'}, 'answer': 'D'}, 89: {'question': 'Why can digital collaboration be important when studying the evolution of educational technology?', 'choices': {'A': 'It prevented communication.', 'B': 'It eliminated the need for knowledge.', 'C': 'It was unrelated to education.', 'D': 'Collaboration tools allow groups to work while apart.'}, 'answer': 'D'}, 90: {'question': 'What relationship is most accurate between video conferencing and synchronous learning?', 'choices': {'A': 'They have no educational relationship.', 'B': 'They were both ancient writing surfaces.', 'C': 'The second replaced learning entirely.', 'D': 'Live video classes allow participants to interact at the same time.'}, 'answer': 'D'}, 91: {'question': 'Which outcome best illustrates the educational impact of AI?', 'choices': {'A': 'AI systems can assist with feedback and individualized activities.', 'B': 'All printed materials disappeared.', 'C': 'Students lost access to information.', 'D': 'Teachers could no longer teach.'}, 'answer': 'A'}, 92: {'question': 'A school wants to use VR effectively. Which idea best fits its educational purpose?', 'choices': {'A': 'Use it without any learning goal.', 'B': 'VR can place learners inside simulated environments.', 'C': 'Use it only as decoration.', 'D': 'Use it to prevent collaboration.'}, 'answer': 'B'}, 93: {'question': 'Why can AR be important when studying the evolution of educational technology?', 'choices': {'A': 'It prevented communication.', 'B': 'It eliminated the need for knowledge.', 'C': 'It was unrelated to education.', 'D': 'AR can overlay digital information onto the physical world.'}, 'answer': 'D'}, 94: {'question': 'What relationship is most accurate between adaptive learning and learner performance?', 'choices': {'A': 'They were both ancient writing surfaces.', 'B': 'Adaptive systems can change activities according to performance.', 'C': 'They have no educational relationship.', 'D': 'The second replaced learning entirely.'}, 'answer': 'B'}, 95: {'question': 'Which outcome best illustrates the educational impact of learning analytics?', 'choices': {'A': 'All printed materials disappeared.', 'B': 'Students lost access to information.', 'C': 'Teachers could no longer teach.', 'D': 'Analytics can help educators interpret learning data.'}, 'answer': 'D'}, 96: {'question': 'A school wants to use digital credentials effectively. Which idea best fits its educational purpose?', 'choices': {'A': 'Use it without any learning goal.', 'B': 'Use it to prevent collaboration.', 'C': 'Digital credentials can document skills or achievements.', 'D': 'Use it only as decoration.'}, 'answer': 'C'}, 97: {'question': 'Why can oral teaching be important when studying the evolution of educational technology?', 'choices': {'A': 'It prevented communication.', 'B': 'It was unrelated to education.', 'C': 'It eliminated the need for knowledge.', 'D': 'Writing made knowledge less dependent on memory alone.'}, 'answer': 'D'}, 98: {'question': 'What relationship is most accurate between writing systems and manuscripts?', 'choices': {'A': 'They have no educational relationship.', 'B': 'The second replaced learning entirely.', 'C': 'Written records could be copied and preserved in manuscripts.', 'D': 'They were both ancient writing surfaces.'}, 'answer': 'C'}, 99: {'question': 'Which outcome best illustrates the educational impact of manuscripts?', 'choices': {'A': 'All printed materials disappeared.', 'B': 'Students lost access to information.', 'C': 'Printing greatly increased the speed and scale of reproduction.', 'D': 'Teachers could no longer teach.'}, 'answer': 'C'}, 100: {'question': 'A school wants to use printing press effectively. Which idea best fits its educational purpose?', 'choices': {'A': 'Use it to prevent collaboration.', 'B': 'Use it without any learning goal.', 'C': 'More accessible printed material supported wider reading.', 'D': 'Use it only as decoration.'}, 'answer': 'C'}}, 'HARD': {1: {'question': "Which conclusion is best supported by the relationship 'oral tradition → writing → printing'?", 'choices': {'A': 'The technologies appeared in reverse order.', 'B': 'The two ideas are unrelated.', 'C': 'The sequence shows increasing ways to preserve and reproduce knowledge.', 'D': 'Technology made learning impossible.'}, 'answer': 'C'}, 2: {'question': 'A student is analyzing this sequence: printing press before radio. What is the strongest interpretation?', 'choices': {'A': 'It proves teachers became unnecessary.', 'B': 'It shows every technology had the same function.', 'C': 'Printing predates broadcast educational media.', 'D': 'It means older methods disappeared immediately.'}, 'answer': 'C'}, 3: {'question': "Which statement would be the best evidence for understanding 'radio before television'?", 'choices': {'A': 'It was created only for entertainment.', 'B': 'It cannot be connected to education.', 'C': 'Radio was an earlier mass electronic broadcast medium.', 'D': 'It had no effect on access to knowledge.'}, 'answer': 'C'}, 4: {'question': "Which scenario most closely matches the educational principle behind 'television before personal computers'?", 'choices': {'A': 'A school removes every form of communication.', 'B': 'Television education became established before widespread personal computing.', 'C': 'Students are prevented from accessing information.', 'D': 'Teachers stop using learning objectives.'}, 'answer': 'B'}, 5: {'question': "Why is 'personal computers before the World Wide Web' useful when explaining the evolution of educational technology?", 'choices': {'A': 'It shows that education has never changed.', 'B': 'It shows that all technologies are identical.', 'C': 'Personal computers became common before the Web transformed online information access.', 'D': 'It proves technology always replaces teachers.'}, 'answer': 'C'}, 6: {'question': "Which conclusion is best supported by the relationship 'World Wide Web before MOOCs'?", 'choices': {'A': 'The two ideas are unrelated.', 'B': 'Technology made learning impossible.', 'C': 'The Web provided the infrastructure for later large-scale online courses.', 'D': 'The technologies appeared in reverse order.'}, 'answer': 'C'}, 7: {'question': 'A student is analyzing this sequence: broadband before modern video learning. What is the strongest interpretation?', 'choices': {'A': 'It means older methods disappeared immediately.', 'B': 'Faster Internet connections made rich online media more practical.', 'C': 'It proves teachers became unnecessary.', 'D': 'It shows every technology had the same function.'}, 'answer': 'B'}, 8: {'question': "Which statement would be the best evidence for understanding 'cloud platforms and mobile devices'?", 'choices': {'A': 'Together they support portable access to learning resources.', 'B': 'It was created only for entertainment.', 'C': 'It cannot be connected to education.', 'D': 'It had no effect on access to knowledge.'}, 'answer': 'A'}, 9: {'question': "Which scenario most closely matches the educational principle behind 'LMS and online learning'?", 'choices': {'A': 'Teachers stop using learning objectives.', 'B': 'A school removes every form of communication.', 'C': 'An LMS organizes digital course materials and activities.', 'D': 'Students are prevented from accessing information.'}, 'answer': 'C'}, 10: {'question': "Why is 'AI and adaptive learning' useful when explaining the evolution of educational technology?", 'choices': {'A': 'It proves technology always replaces teachers.', 'B': 'It shows that all technologies are identical.', 'C': 'Both can support more individualized learning, although they are not identical.', 'D': 'It shows that education has never changed.'}, 'answer': 'C'}, 11: {'question': "Which conclusion is best supported by the relationship 'VR and AR'?", 'choices': {'A': 'VR creates a simulated environment while AR adds digital information to the real world.', 'B': 'The two ideas are unrelated.', 'C': 'Technology made learning impossible.', 'D': 'The technologies appeared in reverse order.'}, 'answer': 'A'}, 12: {'question': 'A student is analyzing this sequence: learning analytics and assessment. What is the strongest interpretation?', 'choices': {'A': 'It shows every technology had the same function.', 'B': 'Analytics can help interpret patterns in learner data.', 'C': 'It proves teachers became unnecessary.', 'D': 'It means older methods disappeared immediately.'}, 'answer': 'B'}, 13: {'question': "Which statement would be the best evidence for understanding 'digital credentials and achievement'?", 'choices': {'A': 'It cannot be connected to education.', 'B': 'Credentials provide evidence of completed learning or demonstrated skills.', 'C': 'It had no effect on access to knowledge.', 'D': 'It was created only for entertainment.'}, 'answer': 'B'}, 14: {'question': "Which scenario most closely matches the educational principle behind 'printing and literacy'?", 'choices': {'A': 'Students are prevented from accessing information.', 'B': 'A school removes every form of communication.', 'C': 'Greater availability of printed material helped expand opportunities for reading.', 'D': 'Teachers stop using learning objectives.'}, 'answer': 'C'}, 15: {'question': "Why is 'manuscripts and scarcity' useful when explaining the evolution of educational technology?", 'choices': {'A': 'It shows that education has never changed.', 'B': 'It proves technology always replaces teachers.', 'C': 'Hand copying made books slower and more expensive to reproduce.', 'D': 'It shows that all technologies are identical.'}, 'answer': 'C'}, 16: {'question': "Which conclusion is best supported by the relationship 'universities and medieval scholarship'?", 'choices': {'A': 'Technology made learning impossible.', 'B': 'Universities provided organized settings for higher learning and debate.', 'C': 'The technologies appeared in reverse order.', 'D': 'The two ideas are unrelated.'}, 'answer': 'B'}, 17: {'question': 'A student is analyzing this sequence: CAI and immediate feedback. What is the strongest interpretation?', 'choices': {'A': 'Computer-based instruction could respond to learner inputs quickly.', 'B': 'It shows every technology had the same function.', 'C': 'It proves teachers became unnecessary.', 'D': 'It means older methods disappeared immediately.'}, 'answer': 'A'}, 18: {'question': "Which statement would be the best evidence for understanding 'PLATO and networked learning'?", 'choices': {'A': 'It was created only for entertainment.', 'B': 'It cannot be connected to education.', 'C': 'PLATO showed that computers could support connected learning experiences.', 'D': 'It had no effect on access to knowledge.'}, 'answer': 'C'}, 19: {'question': "Which scenario most closely matches the educational principle behind 'distance learning and broadcast media'?", 'choices': {'A': 'Students are prevented from accessing information.', 'B': 'Radio and television extended teaching beyond a physical classroom.', 'C': 'A school removes every form of communication.', 'D': 'Teachers stop using learning objectives.'}, 'answer': 'B'}, 20: {'question': "Why is 'technology and teachers' useful when explaining the evolution of educational technology?", 'choices': {'A': 'It shows that education has never changed.', 'B': 'It shows that all technologies are identical.', 'C': 'It proves technology always replaces teachers.', 'D': 'Educational technology generally expands teaching methods rather than automatically eliminating teachers.'}, 'answer': 'D'}, 21: {'question': "Which conclusion is best supported by the relationship 'oral tradition → writing → printing'?", 'choices': {'A': 'The technologies appeared in reverse order.', 'B': 'The sequence shows increasing ways to preserve and reproduce knowledge.', 'C': 'Technology made learning impossible.', 'D': 'The two ideas are unrelated.'}, 'answer': 'B'}, 22: {'question': 'A student is analyzing this sequence: printing press before radio. What is the strongest interpretation?', 'choices': {'A': 'Printing predates broadcast educational media.', 'B': 'It proves teachers became unnecessary.', 'C': 'It shows every technology had the same function.', 'D': 'It means older methods disappeared immediately.'}, 'answer': 'A'}, 23: {'question': "Which statement would be the best evidence for understanding 'radio before television'?", 'choices': {'A': 'Radio was an earlier mass electronic broadcast medium.', 'B': 'It cannot be connected to education.', 'C': 'It was created only for entertainment.', 'D': 'It had no effect on access to knowledge.'}, 'answer': 'A'}, 24: {'question': "Which scenario most closely matches the educational principle behind 'television before personal computers'?", 'choices': {'A': 'Teachers stop using learning objectives.', 'B': 'Television education became established before widespread personal computing.', 'C': 'Students are prevented from accessing information.', 'D': 'A school removes every form of communication.'}, 'answer': 'B'}, 25: {'question': "Why is 'personal computers before the World Wide Web' useful when explaining the evolution of educational technology?", 'choices': {'A': 'It shows that all technologies are identical.', 'B': 'It shows that education has never changed.', 'C': 'Personal computers became common before the Web transformed online information access.', 'D': 'It proves technology always replaces teachers.'}, 'answer': 'C'}, 26: {'question': "Which conclusion is best supported by the relationship 'World Wide Web before MOOCs'?", 'choices': {'A': 'The Web provided the infrastructure for later large-scale online courses.', 'B': 'Technology made learning impossible.', 'C': 'The two ideas are unrelated.', 'D': 'The technologies appeared in reverse order.'}, 'answer': 'A'}, 27: {'question': 'A student is analyzing this sequence: broadband before modern video learning. What is the strongest interpretation?', 'choices': {'A': 'Faster Internet connections made rich online media more practical.', 'B': 'It means older methods disappeared immediately.', 'C': 'It shows every technology had the same function.', 'D': 'It proves teachers became unnecessary.'}, 'answer': 'A'}, 28: {'question': "Which statement would be the best evidence for understanding 'cloud platforms and mobile devices'?", 'choices': {'A': 'It had no effect on access to knowledge.', 'B': 'It cannot be connected to education.', 'C': 'Together they support portable access to learning resources.', 'D': 'It was created only for entertainment.'}, 'answer': 'C'}, 29: {'question': "Which scenario most closely matches the educational principle behind 'LMS and online learning'?", 'choices': {'A': 'Students are prevented from accessing information.', 'B': 'An LMS organizes digital course materials and activities.', 'C': 'Teachers stop using learning objectives.', 'D': 'A school removes every form of communication.'}, 'answer': 'B'}, 30: {'question': "Why is 'AI and adaptive learning' useful when explaining the evolution of educational technology?", 'choices': {'A': 'It shows that all technologies are identical.', 'B': 'Both can support more individualized learning, although they are not identical.', 'C': 'It proves technology always replaces teachers.', 'D': 'It shows that education has never changed.'}, 'answer': 'B'}, 31: {'question': "Which conclusion is best supported by the relationship 'VR and AR'?", 'choices': {'A': 'The technologies appeared in reverse order.', 'B': 'The two ideas are unrelated.', 'C': 'VR creates a simulated environment while AR adds digital information to the real world.', 'D': 'Technology made learning impossible.'}, 'answer': 'C'}, 32: {'question': 'A student is analyzing this sequence: learning analytics and assessment. What is the strongest interpretation?', 'choices': {'A': 'It means older methods disappeared immediately.', 'B': 'It proves teachers became unnecessary.', 'C': 'It shows every technology had the same function.', 'D': 'Analytics can help interpret patterns in learner data.'}, 'answer': 'D'}, 33: {'question': "Which statement would be the best evidence for understanding 'digital credentials and achievement'?", 'choices': {'A': 'It cannot be connected to education.', 'B': 'Credentials provide evidence of completed learning or demonstrated skills.', 'C': 'It was created only for entertainment.', 'D': 'It had no effect on access to knowledge.'}, 'answer': 'B'}, 34: {'question': "Which scenario most closely matches the educational principle behind 'printing and literacy'?", 'choices': {'A': 'A school removes every form of communication.', 'B': 'Greater availability of printed material helped expand opportunities for reading.', 'C': 'Students are prevented from accessing information.', 'D': 'Teachers stop using learning objectives.'}, 'answer': 'B'}, 35: {'question': "Why is 'manuscripts and scarcity' useful when explaining the evolution of educational technology?", 'choices': {'A': 'It shows that education has never changed.', 'B': 'It shows that all technologies are identical.', 'C': 'It proves technology always replaces teachers.', 'D': 'Hand copying made books slower and more expensive to reproduce.'}, 'answer': 'D'}, 36: {'question': "Which conclusion is best supported by the relationship 'universities and medieval scholarship'?", 'choices': {'A': 'The two ideas are unrelated.', 'B': 'Universities provided organized settings for higher learning and debate.', 'C': 'The technologies appeared in reverse order.', 'D': 'Technology made learning impossible.'}, 'answer': 'B'}, 37: {'question': 'A student is analyzing this sequence: CAI and immediate feedback. What is the strongest interpretation?', 'choices': {'A': 'It shows every technology had the same function.', 'B': 'It means older methods disappeared immediately.', 'C': 'Computer-based instruction could respond to learner inputs quickly.', 'D': 'It proves teachers became unnecessary.'}, 'answer': 'C'}, 38: {'question': "Which statement would be the best evidence for understanding 'PLATO and networked learning'?", 'choices': {'A': 'It cannot be connected to education.', 'B': 'It was created only for entertainment.', 'C': 'It had no effect on access to knowledge.', 'D': 'PLATO showed that computers could support connected learning experiences.'}, 'answer': 'D'}, 39: {'question': "Which scenario most closely matches the educational principle behind 'distance learning and broadcast media'?", 'choices': {'A': 'Students are prevented from accessing information.', 'B': 'Teachers stop using learning objectives.', 'C': 'Radio and television extended teaching beyond a physical classroom.', 'D': 'A school removes every form of communication.'}, 'answer': 'C'}, 40: {'question': "Why is 'technology and teachers' useful when explaining the evolution of educational technology?", 'choices': {'A': 'It proves technology always replaces teachers.', 'B': 'It shows that education has never changed.', 'C': 'It shows that all technologies are identical.', 'D': 'Educational technology generally expands teaching methods rather than automatically eliminating teachers.'}, 'answer': 'D'}, 41: {'question': "Which conclusion is best supported by the relationship 'oral tradition → writing → printing'?", 'choices': {'A': 'The sequence shows increasing ways to preserve and reproduce knowledge.', 'B': 'Technology made learning impossible.', 'C': 'The technologies appeared in reverse order.', 'D': 'The two ideas are unrelated.'}, 'answer': 'A'}, 42: {'question': 'A student is analyzing this sequence: printing press before radio. What is the strongest interpretation?', 'choices': {'A': 'Printing predates broadcast educational media.', 'B': 'It proves teachers became unnecessary.', 'C': 'It means older methods disappeared immediately.', 'D': 'It shows every technology had the same function.'}, 'answer': 'A'}, 43: {'question': "Which statement would be the best evidence for understanding 'radio before television'?", 'choices': {'A': 'It was created only for entertainment.', 'B': 'It cannot be connected to education.', 'C': 'It had no effect on access to knowledge.', 'D': 'Radio was an earlier mass electronic broadcast medium.'}, 'answer': 'D'}, 44: {'question': "Which scenario most closely matches the educational principle behind 'television before personal computers'?", 'choices': {'A': 'Television education became established before widespread personal computing.', 'B': 'Students are prevented from accessing information.', 'C': 'Teachers stop using learning objectives.', 'D': 'A school removes every form of communication.'}, 'answer': 'A'}, 45: {'question': "Why is 'personal computers before the World Wide Web' useful when explaining the evolution of educational technology?", 'choices': {'A': 'It shows that all technologies are identical.', 'B': 'Personal computers became common before the Web transformed online information access.', 'C': 'It proves technology always replaces teachers.', 'D': 'It shows that education has never changed.'}, 'answer': 'B'}, 46: {'question': "Which conclusion is best supported by the relationship 'World Wide Web before MOOCs'?", 'choices': {'A': 'The Web provided the infrastructure for later large-scale online courses.', 'B': 'The two ideas are unrelated.', 'C': 'The technologies appeared in reverse order.', 'D': 'Technology made learning impossible.'}, 'answer': 'A'}, 47: {'question': 'A student is analyzing this sequence: broadband before modern video learning. What is the strongest interpretation?', 'choices': {'A': 'Faster Internet connections made rich online media more practical.', 'B': 'It shows every technology had the same function.', 'C': 'It proves teachers became unnecessary.', 'D': 'It means older methods disappeared immediately.'}, 'answer': 'A'}, 48: {'question': "Which statement would be the best evidence for understanding 'cloud platforms and mobile devices'?", 'choices': {'A': 'It cannot be connected to education.', 'B': 'It was created only for entertainment.', 'C': 'It had no effect on access to knowledge.', 'D': 'Together they support portable access to learning resources.'}, 'answer': 'D'}, 49: {'question': "Which scenario most closely matches the educational principle behind 'LMS and online learning'?", 'choices': {'A': 'Teachers stop using learning objectives.', 'B': 'Students are prevented from accessing information.', 'C': 'A school removes every form of communication.', 'D': 'An LMS organizes digital course materials and activities.'}, 'answer': 'D'}, 50: {'question': "Why is 'AI and adaptive learning' useful when explaining the evolution of educational technology?", 'choices': {'A': 'Both can support more individualized learning, although they are not identical.', 'B': 'It shows that education has never changed.', 'C': 'It proves technology always replaces teachers.', 'D': 'It shows that all technologies are identical.'}, 'answer': 'A'}, 51: {'question': "Which conclusion is best supported by the relationship 'VR and AR'?", 'choices': {'A': 'VR creates a simulated environment while AR adds digital information to the real world.', 'B': 'The technologies appeared in reverse order.', 'C': 'The two ideas are unrelated.', 'D': 'Technology made learning impossible.'}, 'answer': 'A'}, 52: {'question': 'A student is analyzing this sequence: learning analytics and assessment. What is the strongest interpretation?', 'choices': {'A': 'It shows every technology had the same function.', 'B': 'It proves teachers became unnecessary.', 'C': 'Analytics can help interpret patterns in learner data.', 'D': 'It means older methods disappeared immediately.'}, 'answer': 'C'}, 53: {'question': "Which statement would be the best evidence for understanding 'digital credentials and achievement'?", 'choices': {'A': 'Credentials provide evidence of completed learning or demonstrated skills.', 'B': 'It had no effect on access to knowledge.', 'C': 'It was created only for entertainment.', 'D': 'It cannot be connected to education.'}, 'answer': 'A'}, 54: {'question': "Which scenario most closely matches the educational principle behind 'printing and literacy'?", 'choices': {'A': 'A school removes every form of communication.', 'B': 'Teachers stop using learning objectives.', 'C': 'Students are prevented from accessing information.', 'D': 'Greater availability of printed material helped expand opportunities for reading.'}, 'answer': 'D'}, 55: {'question': "Why is 'manuscripts and scarcity' useful when explaining the evolution of educational technology?", 'choices': {'A': 'Hand copying made books slower and more expensive to reproduce.', 'B': 'It shows that education has never changed.', 'C': 'It shows that all technologies are identical.', 'D': 'It proves technology always replaces teachers.'}, 'answer': 'A'}, 56: {'question': "Which conclusion is best supported by the relationship 'universities and medieval scholarship'?", 'choices': {'A': 'The technologies appeared in reverse order.', 'B': 'The two ideas are unrelated.', 'C': 'Technology made learning impossible.', 'D': 'Universities provided organized settings for higher learning and debate.'}, 'answer': 'D'}, 57: {'question': 'A student is analyzing this sequence: CAI and immediate feedback. What is the strongest interpretation?', 'choices': {'A': 'It means older methods disappeared immediately.', 'B': 'It proves teachers became unnecessary.', 'C': 'It shows every technology had the same function.', 'D': 'Computer-based instruction could respond to learner inputs quickly.'}, 'answer': 'D'}, 58: {'question': "Which statement would be the best evidence for understanding 'PLATO and networked learning'?", 'choices': {'A': 'PLATO showed that computers could support connected learning experiences.', 'B': 'It was created only for entertainment.', 'C': 'It cannot be connected to education.', 'D': 'It had no effect on access to knowledge.'}, 'answer': 'A'}, 59: {'question': "Which scenario most closely matches the educational principle behind 'distance learning and broadcast media'?", 'choices': {'A': 'Radio and television extended teaching beyond a physical classroom.', 'B': 'Teachers stop using learning objectives.', 'C': 'A school removes every form of communication.', 'D': 'Students are prevented from accessing information.'}, 'answer': 'A'}, 60: {'question': "Why is 'technology and teachers' useful when explaining the evolution of educational technology?", 'choices': {'A': 'It shows that all technologies are identical.', 'B': 'It shows that education has never changed.', 'C': 'Educational technology generally expands teaching methods rather than automatically eliminating teachers.', 'D': 'It proves technology always replaces teachers.'}, 'answer': 'C'}, 61: {'question': "Which conclusion is best supported by the relationship 'oral tradition → writing → printing'?", 'choices': {'A': 'The technologies appeared in reverse order.', 'B': 'The sequence shows increasing ways to preserve and reproduce knowledge.', 'C': 'Technology made learning impossible.', 'D': 'The two ideas are unrelated.'}, 'answer': 'B'}, 62: {'question': 'A student is analyzing this sequence: printing press before radio. What is the strongest interpretation?', 'choices': {'A': 'It shows every technology had the same function.', 'B': 'It proves teachers became unnecessary.', 'C': 'Printing predates broadcast educational media.', 'D': 'It means older methods disappeared immediately.'}, 'answer': 'C'}, 63: {'question': "Which statement would be the best evidence for understanding 'radio before television'?", 'choices': {'A': 'It was created only for entertainment.', 'B': 'Radio was an earlier mass electronic broadcast medium.', 'C': 'It cannot be connected to education.', 'D': 'It had no effect on access to knowledge.'}, 'answer': 'B'}, 64: {'question': "Which scenario most closely matches the educational principle behind 'television before personal computers'?", 'choices': {'A': 'A school removes every form of communication.', 'B': 'Television education became established before widespread personal computing.', 'C': 'Teachers stop using learning objectives.', 'D': 'Students are prevented from accessing information.'}, 'answer': 'B'}, 65: {'question': "Why is 'personal computers before the World Wide Web' useful when explaining the evolution of educational technology?", 'choices': {'A': 'It proves technology always replaces teachers.', 'B': 'It shows that education has never changed.', 'C': 'Personal computers became common before the Web transformed online information access.', 'D': 'It shows that all technologies are identical.'}, 'answer': 'C'}, 66: {'question': "Which conclusion is best supported by the relationship 'World Wide Web before MOOCs'?", 'choices': {'A': 'The two ideas are unrelated.', 'B': 'The Web provided the infrastructure for later large-scale online courses.', 'C': 'The technologies appeared in reverse order.', 'D': 'Technology made learning impossible.'}, 'answer': 'B'}, 67: {'question': 'A student is analyzing this sequence: broadband before modern video learning. What is the strongest interpretation?', 'choices': {'A': 'Faster Internet connections made rich online media more practical.', 'B': 'It proves teachers became unnecessary.', 'C': 'It means older methods disappeared immediately.', 'D': 'It shows every technology had the same function.'}, 'answer': 'A'}, 68: {'question': "Which statement would be the best evidence for understanding 'cloud platforms and mobile devices'?", 'choices': {'A': 'It had no effect on access to knowledge.', 'B': 'It was created only for entertainment.', 'C': 'It cannot be connected to education.', 'D': 'Together they support portable access to learning resources.'}, 'answer': 'D'}, 69: {'question': "Which scenario most closely matches the educational principle behind 'LMS and online learning'?", 'choices': {'A': 'A school removes every form of communication.', 'B': 'Teachers stop using learning objectives.', 'C': 'An LMS organizes digital course materials and activities.', 'D': 'Students are prevented from accessing information.'}, 'answer': 'C'}, 70: {'question': "Why is 'AI and adaptive learning' useful when explaining the evolution of educational technology?", 'choices': {'A': 'It shows that all technologies are identical.', 'B': 'It proves technology always replaces teachers.', 'C': 'Both can support more individualized learning, although they are not identical.', 'D': 'It shows that education has never changed.'}, 'answer': 'C'}, 71: {'question': "Which conclusion is best supported by the relationship 'VR and AR'?", 'choices': {'A': 'VR creates a simulated environment while AR adds digital information to the real world.', 'B': 'The two ideas are unrelated.', 'C': 'Technology made learning impossible.', 'D': 'The technologies appeared in reverse order.'}, 'answer': 'A'}, 72: {'question': 'A student is analyzing this sequence: learning analytics and assessment. What is the strongest interpretation?', 'choices': {'A': 'It shows every technology had the same function.', 'B': 'It means older methods disappeared immediately.', 'C': 'It proves teachers became unnecessary.', 'D': 'Analytics can help interpret patterns in learner data.'}, 'answer': 'D'}, 73: {'question': "Which statement would be the best evidence for understanding 'digital credentials and achievement'?", 'choices': {'A': 'It cannot be connected to education.', 'B': 'It had no effect on access to knowledge.', 'C': 'It was created only for entertainment.', 'D': 'Credentials provide evidence of completed learning or demonstrated skills.'}, 'answer': 'D'}, 74: {'question': "Which scenario most closely matches the educational principle behind 'printing and literacy'?", 'choices': {'A': 'A school removes every form of communication.', 'B': 'Students are prevented from accessing information.', 'C': 'Teachers stop using learning objectives.', 'D': 'Greater availability of printed material helped expand opportunities for reading.'}, 'answer': 'D'}, 75: {'question': "Why is 'manuscripts and scarcity' useful when explaining the evolution of educational technology?", 'choices': {'A': 'It shows that all technologies are identical.', 'B': 'It shows that education has never changed.', 'C': 'Hand copying made books slower and more expensive to reproduce.', 'D': 'It proves technology always replaces teachers.'}, 'answer': 'C'}, 76: {'question': "Which conclusion is best supported by the relationship 'universities and medieval scholarship'?", 'choices': {'A': 'The technologies appeared in reverse order.', 'B': 'Technology made learning impossible.', 'C': 'The two ideas are unrelated.', 'D': 'Universities provided organized settings for higher learning and debate.'}, 'answer': 'D'}, 77: {'question': 'A student is analyzing this sequence: CAI and immediate feedback. What is the strongest interpretation?', 'choices': {'A': 'It shows every technology had the same function.', 'B': 'It means older methods disappeared immediately.', 'C': 'It proves teachers became unnecessary.', 'D': 'Computer-based instruction could respond to learner inputs quickly.'}, 'answer': 'D'}, 78: {'question': "Which statement would be the best evidence for understanding 'PLATO and networked learning'?", 'choices': {'A': 'It had no effect on access to knowledge.', 'B': 'PLATO showed that computers could support connected learning experiences.', 'C': 'It was created only for entertainment.', 'D': 'It cannot be connected to education.'}, 'answer': 'B'}, 79: {'question': "Which scenario most closely matches the educational principle behind 'distance learning and broadcast media'?", 'choices': {'A': 'Radio and television extended teaching beyond a physical classroom.', 'B': 'A school removes every form of communication.', 'C': 'Teachers stop using learning objectives.', 'D': 'Students are prevented from accessing information.'}, 'answer': 'A'}, 80: {'question': "Why is 'technology and teachers' useful when explaining the evolution of educational technology?", 'choices': {'A': 'It shows that education has never changed.', 'B': 'It proves technology always replaces teachers.', 'C': 'It shows that all technologies are identical.', 'D': 'Educational technology generally expands teaching methods rather than automatically eliminating teachers.'}, 'answer': 'D'}, 81: {'question': "Which conclusion is best supported by the relationship 'oral tradition → writing → printing'?", 'choices': {'A': 'The two ideas are unrelated.', 'B': 'The sequence shows increasing ways to preserve and reproduce knowledge.', 'C': 'Technology made learning impossible.', 'D': 'The technologies appeared in reverse order.'}, 'answer': 'B'}, 82: {'question': 'A student is analyzing this sequence: printing press before radio. What is the strongest interpretation?', 'choices': {'A': 'It shows every technology had the same function.', 'B': 'It proves teachers became unnecessary.', 'C': 'It means older methods disappeared immediately.', 'D': 'Printing predates broadcast educational media.'}, 'answer': 'D'}, 83: {'question': "Which statement would be the best evidence for understanding 'radio before television'?", 'choices': {'A': 'It was created only for entertainment.', 'B': 'It had no effect on access to knowledge.', 'C': 'Radio was an earlier mass electronic broadcast medium.', 'D': 'It cannot be connected to education.'}, 'answer': 'C'}, 84: {'question': "Which scenario most closely matches the educational principle behind 'television before personal computers'?", 'choices': {'A': 'Teachers stop using learning objectives.', 'B': 'Students are prevented from accessing information.', 'C': 'A school removes every form of communication.', 'D': 'Television education became established before widespread personal computing.'}, 'answer': 'D'}, 85: {'question': "Why is 'personal computers before the World Wide Web' useful when explaining the evolution of educational technology?", 'choices': {'A': 'It shows that education has never changed.', 'B': 'It proves technology always replaces teachers.', 'C': 'Personal computers became common before the Web transformed online information access.', 'D': 'It shows that all technologies are identical.'}, 'answer': 'C'}, 86: {'question': "Which conclusion is best supported by the relationship 'World Wide Web before MOOCs'?", 'choices': {'A': 'Technology made learning impossible.', 'B': 'The two ideas are unrelated.', 'C': 'The technologies appeared in reverse order.', 'D': 'The Web provided the infrastructure for later large-scale online courses.'}, 'answer': 'D'}, 87: {'question': 'A student is analyzing this sequence: broadband before modern video learning. What is the strongest interpretation?', 'choices': {'A': 'It means older methods disappeared immediately.', 'B': 'It shows every technology had the same function.', 'C': 'Faster Internet connections made rich online media more practical.', 'D': 'It proves teachers became unnecessary.'}, 'answer': 'C'}, 88: {'question': "Which statement would be the best evidence for understanding 'cloud platforms and mobile devices'?", 'choices': {'A': 'It had no effect on access to knowledge.', 'B': 'It was created only for entertainment.', 'C': 'It cannot be connected to education.', 'D': 'Together they support portable access to learning resources.'}, 'answer': 'D'}, 89: {'question': "Which scenario most closely matches the educational principle behind 'LMS and online learning'?", 'choices': {'A': 'Teachers stop using learning objectives.', 'B': 'A school removes every form of communication.', 'C': 'Students are prevented from accessing information.', 'D': 'An LMS organizes digital course materials and activities.'}, 'answer': 'D'}, 90: {'question': "Why is 'AI and adaptive learning' useful when explaining the evolution of educational technology?", 'choices': {'A': 'It shows that all technologies are identical.', 'B': 'It proves technology always replaces teachers.', 'C': 'It shows that education has never changed.', 'D': 'Both can support more individualized learning, although they are not identical.'}, 'answer': 'D'}, 91: {'question': "Which conclusion is best supported by the relationship 'VR and AR'?", 'choices': {'A': 'VR creates a simulated environment while AR adds digital information to the real world.', 'B': 'The two ideas are unrelated.', 'C': 'The technologies appeared in reverse order.', 'D': 'Technology made learning impossible.'}, 'answer': 'A'}, 92: {'question': 'A student is analyzing this sequence: learning analytics and assessment. What is the strongest interpretation?', 'choices': {'A': 'It proves teachers became unnecessary.', 'B': 'Analytics can help interpret patterns in learner data.', 'C': 'It shows every technology had the same function.', 'D': 'It means older methods disappeared immediately.'}, 'answer': 'B'}, 93: {'question': "Which statement would be the best evidence for understanding 'digital credentials and achievement'?", 'choices': {'A': 'It cannot be connected to education.', 'B': 'It had no effect on access to knowledge.', 'C': 'It was created only for entertainment.', 'D': 'Credentials provide evidence of completed learning or demonstrated skills.'}, 'answer': 'D'}, 94: {'question': "Which scenario most closely matches the educational principle behind 'printing and literacy'?", 'choices': {'A': 'Teachers stop using learning objectives.', 'B': 'Greater availability of printed material helped expand opportunities for reading.', 'C': 'A school removes every form of communication.', 'D': 'Students are prevented from accessing information.'}, 'answer': 'B'}, 95: {'question': "Why is 'manuscripts and scarcity' useful when explaining the evolution of educational technology?", 'choices': {'A': 'It proves technology always replaces teachers.', 'B': 'It shows that all technologies are identical.', 'C': 'It shows that education has never changed.', 'D': 'Hand copying made books slower and more expensive to reproduce.'}, 'answer': 'D'}, 96: {'question': "Which conclusion is best supported by the relationship 'universities and medieval scholarship'?", 'choices': {'A': 'The technologies appeared in reverse order.', 'B': 'The two ideas are unrelated.', 'C': 'Universities provided organized settings for higher learning and debate.', 'D': 'Technology made learning impossible.'}, 'answer': 'C'}, 97: {'question': 'A student is analyzing this sequence: CAI and immediate feedback. What is the strongest interpretation?', 'choices': {'A': 'It means older methods disappeared immediately.', 'B': 'It shows every technology had the same function.', 'C': 'It proves teachers became unnecessary.', 'D': 'Computer-based instruction could respond to learner inputs quickly.'}, 'answer': 'D'}, 98: {'question': "Which statement would be the best evidence for understanding 'PLATO and networked learning'?", 'choices': {'A': 'It had no effect on access to knowledge.', 'B': 'It was created only for entertainment.', 'C': 'PLATO showed that computers could support connected learning experiences.', 'D': 'It cannot be connected to education.'}, 'answer': 'C'}, 99: {'question': "Which scenario most closely matches the educational principle behind 'distance learning and broadcast media'?", 'choices': {'A': 'Teachers stop using learning objectives.', 'B': 'A school removes every form of communication.', 'C': 'Radio and television extended teaching beyond a physical classroom.', 'D': 'Students are prevented from accessing information.'}, 'answer': 'C'}, 100: {'question': "Why is 'technology and teachers' useful when explaining the evolution of educational technology?", 'choices': {'A': 'It proves technology always replaces teachers.', 'B': 'It shows that all technologies are identical.', 'C': 'Educational technology generally expands teaching methods rather than automatically eliminating teachers.', 'D': 'It shows that education has never changed.'}, 'answer': 'C'}}}

if any(len(v) != 100 for v in DIFFICULTY_QUESTIONS.values()):
    print("ERROR: Each difficulty must contain exactly 100 questions.")
    pygame.quit()
    sys.exit()

BOARD_X, BOARD_Y, TILE_SIZE = 30, 70, 60

boost_tiles={7:12,16:25,28:40,35:52,47:63,58:75,69:84,79:94}
setback_tiles={13:5,24:15,39:27,50:34,62:45,73:56,87:70,96:81}
special_tiles={10,20,30,40,50,60,70,80,90}

roll_button=pygame.Rect(755,600,330,65)
continue_button=pygame.Rect(450,500,300,70)
restart_button=pygame.Rect(450,500,300,70)
answer_buttons=[
    pygame.Rect(100,400,480,65), pygame.Rect(620,400,480,65),
    pygame.Rect(100,485,480,65), pygame.Rect(620,485,480,65)
]
# Upper-left navigation: BACK + three symbol-only icons
ICON_SIZE=48
# Compact horizontal navigation in the upper-left.
back_button = pygame.Rect(16, 16, ICON_SIZE, ICON_SIZE)
mechanics_button = pygame.Rect(72, 16, ICON_SIZE, ICON_SIZE)
change_difficulty_button = pygame.Rect(128, 16, ICON_SIZE, ICON_SIZE)
study_button = pygame.Rect(184, 16, ICON_SIZE, ICON_SIZE)

mechanics_close_button=pygame.Rect(500,640,200,55)
study_close_button=pygame.Rect(500,650,200,55)

difficulty_buttons=[
    (pygame.Rect(180,235,840,92),"EASY",GREEN),
    (pygame.Rect(180,345,840,92),"AVERAGE",YELLOW),
    (pygame.Rect(180,455,840,92),"HARD",RED),
]

rabbit_position=frog_position=1
rabbit_score=frog_score=0
rabbit_correct=frog_correct=0
current_player=1
dice_value=1
target_position=1
movement_start=movement_end=1
movement_timer=0
result_message=""
answer_correct=False
difficulty=None
game_state="home"
show_mechanics=False
show_change_difficulty=False
show_home=False

# STUDY AREA
show_study=False
study_scroll=0
study_max_scroll=0

# Navigation / visual polish
home_button = back_button
show_change_difficulty=False

# Smooth movement animation
movement_progress=0.0
movement_from=1
movement_to=1

question_order=[]
question_index=0

def tile_position(number):
    row=(number-1)//10
    col=(number-1)%10
    if row%2: col=9-col
    return BOARD_X+col*TILE_SIZE, BOARD_Y+(9-row)*TILE_SIZE


def draw_shadow_rect(rect, radius=16, shadow_offset=6, shadow_color=(0,0,0,55)):
    shadow=pygame.Surface((rect.width+20,rect.height+20),pygame.SRCALPHA)
    pygame.draw.rect(shadow,shadow_color,(10,10,rect.width,rect.height),border_radius=radius)
    screen.blit(shadow,(rect.x-shadow_offset,rect.y-shadow_offset))


def draw_card(rect, fill=(248,250,253), border=(190,200,215), radius=16):
    draw_shadow_rect(rect,radius)
    pygame.draw.rect(screen,fill,rect,border_radius=radius)
    pygame.draw.rect(screen,border,rect,2,border_radius=radius)


def draw_gradient_background(top=(235,243,250), bottom=(202,220,235)):
    for y in range(HEIGHT):
        t=y/max(HEIGHT-1,1)
        c=tuple(int(top[i]*(1-t)+bottom[i]*t) for i in range(3))
        pygame.draw.line(screen,c,(0,y),(WIDTH,y))


def draw_ladder(start,end):
    """Polished wooden ladder with rails, rungs, highlights, and shadows."""
    sx,sy=tile_position(start); ex,ey=tile_position(end)
    sx+=TILE_SIZE//2; sy+=TILE_SIZE//2
    ex+=TILE_SIZE//2; ey+=TILE_SIZE//2
    dx,dy=ex-sx,ey-sy
    length=max(math.hypot(dx,dy),1)
    ox=-dy/length*9; oy=dx/length*9

    a=(sx+ox,sy+oy); b=(ex+ox,ey+oy)
    c=(sx-ox,sy-oy); d=(ex-ox,ey-oy)

    pygame.draw.line(screen,(65,45,30),a,b,8)
    pygame.draw.line(screen,(65,45,30),c,d,8)
    pygame.draw.line(screen,(176,111,48),a,b,5)
    pygame.draw.line(screen,(176,111,48),c,d,5)

    for i in range(1,8):
        t=i/8
        cx=sx+dx*t; cy=sy+dy*t
        left=(cx+ox,cy+oy); right=(cx-ox,cy-oy)
        pygame.draw.line(screen,(65,45,30),left,right,7)
        pygame.draw.line(screen,(211,145,69),left,right,4)


def draw_snake(start,end):
    """Detailed cartoon-realistic snake using layered segments, eyes, and head."""
    sx,sy=tile_position(start); ex,ey=tile_position(end)
    sx+=30; sy+=30; ex+=30; ey+=30

    dx,dy=ex-sx,ey-sy
    length=max(math.hypot(dx,dy),1)
    nx=-dy/length; ny=dx/length

    points=[]
    segments=28
    for i in range(segments+1):
        t=i/segments
        wave=11*math.sin(t*math.pi*4)
        points.append((sx+dx*t+nx*wave,sy+dy*t+ny*wave))

    # shadow
    shadow=[(x+2,y+4) for x,y in points]
    pygame.draw.lines(screen,(55,55,55),False,shadow,13)
    pygame.draw.lines(screen,(52,105,54),False,points,13)
    pygame.draw.lines(screen,(103,165,78),False,points,9)

    # scales / highlights
    for i in range(2,len(points)-2,2):
        x,y=points[i]
        pygame.draw.circle(screen,(142,190,91),(int(x),int(y)),3)

    hx,hy=points[0]
    angle=math.atan2(points[1][1]-hy,points[1][0]-hx)
    pygame.draw.circle(screen,(38,86,42),(int(hx),int(hy)),12)
    pygame.draw.circle(screen,(112,172,80),(int(hx),int(hy)),9)

    # eyes
    side_x=-math.sin(angle)*5; side_y=math.cos(angle)*5
    for s in (-1,1):
        exx=hx+math.cos(angle)*5+side_x*s
        eyy=hy+math.sin(angle)*5+side_y*s
        pygame.draw.circle(screen,WHITE,(int(exx),int(eyy)),3)
        pygame.draw.circle(screen,BLACK,(int(exx),int(eyy)),1)

    # tongue
    tx=hx+math.cos(angle)*18; ty=hy+math.sin(angle)*18
    pygame.draw.line(screen,(150,35,45),(hx+math.cos(angle)*8,hy+math.sin(angle)*8),(tx,ty),2)
    pygame.draw.line(screen,(150,35,45),(tx,ty),(tx+math.cos(angle+0.5)*5,ty+math.sin(angle+0.5)*5),2)
    pygame.draw.line(screen,(150,35,45),(tx,ty),(tx+math.cos(angle-0.5)*5,ty+math.sin(angle-0.5)*5),2)


def draw_board():
    # Board backing
    board=pygame.Rect(20,60,620,620)
    draw_shadow_rect(board,20,6,(0,0,0,65))
    pygame.draw.rect(screen,(76,55,38),board,border_radius=20)
    pygame.draw.rect(screen,(171,119,65),board.inflate(-8,-8),border_radius=16)

    for number in range(1,101):
        x,y=tile_position(number)
        rect=pygame.Rect(x+2,y+2,TILE_SIZE-4,TILE_SIZE-4)

        if number in boost_tiles:
            color=(214,239,214)
            border=(65,145,75)
        elif number in setback_tiles:
            color=(246,218,218)
            border=(175,65,65)
        elif number in special_tiles:
            color=(255,239,173)
            border=(194,151,36)
        elif number%2==0:
            color=(247,248,250)
            border=(205,210,218)
        else:
            color=(232,238,243)
            border=(195,202,211)

        pygame.draw.rect(screen,color,rect,border_radius=7)
        pygame.draw.rect(screen,border,rect,1,border_radius=7)

        # subtle tile shine
        pygame.draw.line(screen,(255,255,255),(x+8,y+9),(x+TILE_SIZE-8,y+9),1)

        number_text=FONT_SMALL.render(str(number),True,(55,60,68))
        screen.blit(number_text,(x+7,y+6))

        if number in boost_tiles:
            pygame.draw.circle(screen,(72,155,78),(x+48,y+48),5)
        elif number in setback_tiles:
            pygame.draw.circle(screen,(185,70,70),(x+48,y+48),5)
        elif number in special_tiles:
            pygame.draw.circle(screen,(211,164,40),(x+48,y+48),5)

    for start_tile,end_tile in boost_tiles.items():
        draw_ladder(start_tile,end_tile)
    for start_tile,end_tile in setback_tiles.items():
        draw_snake(start_tile,end_tile)

    # Board legend
    legend_y=690
    items=[
        ((72,155,78),"Ladder • Technology Boost"),
        ((185,70,70),"Snake • Technology Setback"),
        ((211,164,40),"Gold • Knowledge Tile")
    ]
    x=30
    for color,label in items:
        pygame.draw.circle(screen,color,(x+6,legend_y+9),6)
        s=FONT_SMALL.render(label,True,(55,60,68))
        screen.blit(s,(x+18,legend_y))
        x+=s.get_width()+38


def _draw_rabbit_at(x,y):
    cx=x+30; cy=y+34
    pygame.draw.ellipse(screen,(115,105,112),(x+10,y+46,40,10))
    # ears
    pygame.draw.ellipse(screen,(235,220,226),(cx-19,cy-42,13,38))
    pygame.draw.ellipse(screen,(235,220,226),(cx+6,cy-42,13,38))
    pygame.draw.ellipse(screen,(199,142,161),(cx-14,cy-37,5,27))
    pygame.draw.ellipse(screen,(199,142,161),(cx+9,cy-37,5,27))
    # body with highlight
    pygame.draw.ellipse(screen,(211,177,190),(cx-21,cy+2,42,31))
    pygame.draw.ellipse(screen,(240,211,220),(cx-18,cy-1,36,27))
    pygame.draw.circle(screen,(242,216,224),(cx,cy-5),18)
    pygame.draw.circle(screen,(252,233,239),(cx-7,cy-10),6)
    # eyes
    for ex in (cx-6,cx+6):
        pygame.draw.ellipse(screen,(38,35,40),(ex-3,cy-10,6,8))
        pygame.draw.circle(screen,WHITE,(ex-1,cy-9),1)
    pygame.draw.polygon(screen,(170,70,105),[(cx,cy+1),(cx+4,cy+4),(cx,cy+7),(cx-4,cy+4)])
    pygame.draw.line(screen,(100,70,75),(cx,cy+7),(cx,cy+11),1)
    # whiskers
    for dy in (-2,3):
        pygame.draw.line(screen,(130,110,118),(cx-3,cy+4),(cx-18,cy+dy),1)
        pygame.draw.line(screen,(130,110,118),(cx+3,cy+4),(cx+18,cy+dy),1)
    # paws
    pygame.draw.ellipse(screen,(245,223,230),(cx-18,cy+25,12,9))
    pygame.draw.ellipse(screen,(245,223,230),(cx+6,cy+25,12,9))

def draw_rabbit(p):
    x,y=tile_position(p); _draw_rabbit_at(x,y)

def _draw_frog_at(x,y):
    cx=x+30; cy=y+33
    pygame.draw.ellipse(screen,(105,105,105),(x+8,y+46,44,10))
    pygame.draw.ellipse(screen,(49,112,55),(cx-23,cy+3,46,31))
    pygame.draw.ellipse(screen,(91,170,91),(cx-21,cy-9,42,34))
    # textured back spots
    for ox,oy,r in [(-13,5,3),(8,10,2),(14,0,3),(-5,14,2)]:
        pygame.draw.circle(screen,(59,130,63),(cx+ox,cy+oy),r)
    for ex in (cx-13,cx+13):
        pygame.draw.circle(screen,(65,143,70),(ex,cy-17),10)
        pygame.draw.circle(screen,(229,242,206),(ex,cy-18),7)
        pygame.draw.circle(screen,(32,40,30),(ex,cy-18),3)
        pygame.draw.circle(screen,WHITE,(ex-1,cy-19),1)
    pygame.draw.arc(screen,(25,60,29),(cx-14,cy-3,28,18),0,math.pi,2)
    pygame.draw.ellipse(screen,(112,190,111),(cx-14,cy+18,28,10))
    pygame.draw.ellipse(screen,(68,139,72),(cx-28,cy+21,18,10))
    pygame.draw.ellipse(screen,(68,139,72),(cx+10,cy+21,18,10))

def draw_frog(p):
    x,y=tile_position(p); _draw_frog_at(x,y)


def draw_button(rect,text,color, font=None):
    draw_shadow_rect(rect,12,3,(0,0,0,55))
    pygame.draw.rect(screen,color,rect,border_radius=14)
    pygame.draw.rect(screen,(72,82,96),rect,2,border_radius=14)
    highlight=pygame.Rect(rect.x+3,rect.y+3,rect.width-6,max(7,rect.height//3))
    pygame.draw.rect(screen,(255,255,255),highlight,border_radius=10)
    lower=pygame.Rect(rect.x+3,rect.y+rect.height//3,rect.width-6,rect.height*2//3-3)
    pygame.draw.rect(screen,color,lower,border_radius=10)
    font = font or FONT_MEDIUM
    # Fit long labels instead of letting them overflow.
    f=font
    while f.get_height()>18 and f.size(text)[0] > rect.width-28:
        size=max(18,f.get_height()-2)
        f=pygame.font.Font(None,size)
    surf=f.render(text,True,(35,40,48))
    screen.blit(surf,surf.get_rect(center=rect.center))

def draw_nav_icon(rect, kind, label, mouse_pos=None):
    """Draw a custom vector icon so it never depends on missing Unicode glyphs."""
    hovered = mouse_pos is not None and rect.collidepoint(mouse_pos)
    draw_shadow_rect(rect, 18, 4, (0,0,0,55))
    pygame.draw.rect(screen, (248,250,252), rect, border_radius=18)
    pygame.draw.rect(screen, (65,145,210) if hovered else (135,155,175), rect,
                     3 if hovered else 2, border_radius=18)

    cx, cy = rect.center
    ink=(39,65,89)

    if kind == 'help':
        pygame.draw.circle(screen, ink, (cx,cy), 16, 3)
        qfont=pygame.font.Font(None, 34)
        q=qfont.render('?', True, ink)
        screen.blit(q, q.get_rect(center=(cx,cy-1)))
    elif kind == 'difficulty':
        # Three ascending bars + star-like sparkle
        for i,h in enumerate((10,17,24)):
            x=cx-19+i*14
            y=cy+13-h
            pygame.draw.rect(screen, ink, (x,y,8,h), border_radius=2)
        pygame.draw.circle(screen, (240,195,50), (cx+15,cy-14), 4)
        for dx,dy in ((0,-7),(0,7),(-7,0),(7,0)):
            pygame.draw.line(screen,(240,195,50),(cx+15,cy-14),(cx+15+dx,cy-14+dy),2)
    elif kind == 'study':
        # Open book
        left=[(cx-20,cy-15),(cx-4,cy-11),(cx-4,cy+18),(cx-20,cy+14)]
        right=[(cx+20,cy-15),(cx+4,cy-11),(cx+4,cy+18),(cx+20,cy+14)]
        pygame.draw.polygon(screen, ink, left)
        pygame.draw.polygon(screen, ink, right)
        inner=(248,250,252)
        left2=[(cx-17,cy-12),(cx-7,cy-9),(cx-7,cy+14),(cx-17,cy+11)]
        right2=[(cx+17,cy-12),(cx+7,cy-9),(cx+7,cy+14),(cx+17,cy+11)]
        pygame.draw.polygon(screen, inner, left2)
        pygame.draw.polygon(screen, inner, right2)
        pygame.draw.line(screen, ink, (cx,cy-8),(cx,cy+16),2)

    if hovered:
        tooltip_font=FONT_SMALL
        text_surface=tooltip_font.render(label,True,WHITE)
        tooltip_width=text_surface.get_width()+28
        tooltip_height=text_surface.get_height()+16
        tooltip=pygame.Rect(rect.left-tooltip_width-10,
                            rect.centery-tooltip_height//2,
                            tooltip_width,tooltip_height)
        if tooltip.left < 5:
            tooltip.left=5
        draw_shadow_rect(tooltip,10,3,(0,0,0,60))
        pygame.draw.rect(screen,(39,65,89),tooltip,border_radius=10)
        screen.blit(text_surface,text_surface.get_rect(center=tooltip.center))


def draw_home_button(rect, mouse_pos=None):
    """Symbol-only back button. Hover shows HOME."""
    hovered = mouse_pos is not None and rect.collidepoint(mouse_pos)
    draw_shadow_rect(rect, 14, 3, (0,0,0,50))
    fill=(225,239,250) if hovered else (248,250,252)
    border=(65,145,210) if hovered else (135,155,175)
    pygame.draw.rect(screen,fill,rect,border_radius=14)
    pygame.draw.rect(screen,border,rect,2,border_radius=14)

    # Supported Pygame vector back arrow -- no Unicode dependency.
    cx,cy=rect.center
    ink=(39,65,89)
    pygame.draw.line(screen,ink,(cx+11,cy),(cx-7,cy),4)
    pygame.draw.polygon(screen,ink,[(cx-11,cy),(cx-1,cy-9),(cx-1,cy+9)])

    if hovered:
        text_surface=FONT_SMALL.render('BACK',True,WHITE)
        tooltip=pygame.Rect(rect.right+10, rect.centery-text_surface.get_height()//2-8,
                            text_surface.get_width()+24, text_surface.get_height()+16)
        draw_shadow_rect(tooltip,10,3,(0,0,0,60))
        pygame.draw.rect(screen,(39,65,89),tooltip,border_radius=10)
        screen.blit(text_surface,text_surface.get_rect(center=tooltip.center))


def draw_wrapped(text,font,color,x,y,max_width,line_gap=6):
    # Supports explicit newlines and centers every line.
    all_lines=[]
    for paragraph in str(text).split("\\n"):
        words=paragraph.split()
        if not words:
            all_lines.append("")
            continue
        line=""
        for word in words:
            test=(line+" "+word).strip()
            if font.size(test)[0] <= max_width:
                line=test
            else:
                if line:
                    all_lines.append(line)
                line=word
        if line:
            all_lines.append(line)

    line_h=font.get_height()+line_gap
    for line in all_lines:
        if line:
            s=font.render(line,True,color)
            screen.blit(s,s.get_rect(centerx=x,y=y))
        y+=line_h
    return y


def draw_panel():
    panel=pygame.Rect(660,120,510,555)
    draw_card(panel,(249,250,252),(185,194,207),20)

    # Header
    pygame.draw.rect(screen,(39,65,89),(panel.x,panel.y,panel.width,78),border_radius=20)
    pygame.draw.rect(screen,(39,65,89),(panel.x,panel.y+35,panel.width,43))

    title=FONT_LARGE.render("TECHNOLOGY QUEST",True,WHITE)
    screen.blit(title,title.get_rect(center=(panel.centerx,panel.y+38)))

    # player cards
    rcard=pygame.Rect(690,220,215,92)
    fcard=pygame.Rect(925,220,215,92)
    draw_card(rcard,(255,239,245),(210,150,170),14)
    draw_card(fcard,(233,249,235),(130,180,135),14)

    screen.blit(FONT_MEDIUM.render("RABBIT",True,RABBIT_DARK),(705,230))
    screen.blit(FONT.render(f"Tile {rabbit_position}",True,(60,65,70)),(705,270))
    screen.blit(FONT_MEDIUM.render("FROG",True,FROG_DARK),(940,230))
    screen.blit(FONT.render(f"Tile {frog_position}",True,(60,65,70)),(940,270))

    # score
    score_box=pygame.Rect(690,330,450,75)
    draw_card(score_box,(242,246,250),(205,212,220),12)
    screen.blit(FONT.render(f"Rabbit Score: {rabbit_score}",True,RABBIT_DARK),(710,345))
    screen.blit(FONT.render(f"Frog Score: {frog_score}",True,FROG_DARK),(925,345))

    # turn
    turn="RABBIT'S TURN" if current_player==1 else "FROG'S TURN"
    col=RABBIT_DARK if current_player==1 else FROG_DARK
    turn_box=pygame.Rect(690,420,450,58)
    draw_card(turn_box,(255,255,255),(210,215,220),12)
    s=FONT_LARGE.render(turn,True,col)
    screen.blit(s,s.get_rect(center=turn_box.center))

    # difficulty and dice
    info=pygame.Rect(690,495,450,65)
    draw_card(info,(247,248,250),(210,215,220),12)
    screen.blit(FONT.render(f"Difficulty: {difficulty}",True,PURPLE),(710,512))
    screen.blit(FONT.render(f"Dice: {dice_value}",True,(55,60,68)),(955,512))

    correct=FONT_SMALL.render(
        f"Correct answers  •  Rabbit {rabbit_correct}   Frog {frog_correct}",
        True,(70,75,82)
    )
    screen.blit(correct,correct.get_rect(center=(915,590)))


def draw_mechanics():
    overlay=pygame.Surface((WIDTH,HEIGHT),pygame.SRCALPHA)
    overlay.fill((8,18,30,220))
    screen.blit(overlay,(0,0))

    box=pygame.Rect(135,55,930,635)
    draw_card(box,(248,250,252),(135,155,175),22)

    header=pygame.Rect(135,55,930,100)
    pygame.draw.rect(screen,(39,65,89),header,border_radius=22)
    pygame.draw.rect(screen,(39,65,89),(135,105,930,50))

    title=FONT_TITLE.render("HOW TO PLAY",True,WHITE)
    screen.blit(title,title.get_rect(center=(600,105)))
    draw_home_button(back_button, pygame.mouse.get_pos())

    mechanics=[
        ("1. CHOOSE DIFFICULTY","Choose Easy, Average, or Hard before starting. You can also change difficulty during the game."),
        ("2. ROLL THE DICE","On your turn, click ROLL DICE. The number rolled determines how far you may move."),
        ("3. ANSWER THE QUESTION","Choose A, B, C, or D. A correct answer lets your character move and awards 2 points."),
        ("4. SPECIAL TILES","Ladders move you forward, snakes move you backward, and gold Knowledge Tiles award an extra point."),
        ("5. REACH TILE 100","Keep taking turns. The first player to correctly reach Tile 100 wins the game.")
    ]

    y=175
    for title_text,desc in mechanics:
        title_s=FONT_MEDIUM.render(title_text,True,(128,62,87))
        screen.blit(title_s,(190,y))
        y+=34
        y=draw_wrapped(desc,FONT,(55,60,68),600,y,770,4)
        y+=14

    draw_button(mechanics_close_button,"CLOSE",YELLOW)


def draw_study():
    """Draw the interactive Technology History Study Area."""
    global study_max_scroll

    # Darkened background.
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((8, 18, 30, 225))
    screen.blit(overlay, (0, 0))

    box = pygame.Rect(95, 35, 1010, 680)
    draw_card(box, (248, 250, 252), (115, 140, 165), 24)

    # Header.
    header = pygame.Rect(box.x, box.y, box.width, 92)
    pygame.draw.rect(screen, (39, 65, 89), header, border_radius=24)
    pygame.draw.rect(
        screen, (39, 65, 89),
        (header.x, header.bottom - 24, header.width, 24)
    )

    title = FONT_TITLE.render("STUDY AREA", True, WHITE)
    screen.blit(title, title.get_rect(center=(600, 78)))
    draw_home_button(back_button, pygame.mouse.get_pos())

    subtitle = FONT_SMALL.render(
        "Review the evolution of educational technology before you play.",
        True, (225, 235, 242)
    )
    screen.blit(subtitle, subtitle.get_rect(center=(600, 111)))

    # Study content.
    study_sections = [
        (
            "1. FOUNDATIONS — ORAL TRADITION, MEMORY, AND OBSERVATION",
            "The earliest forms of education did not depend on machines or printed materials. Knowledge was passed from one person to another through speaking, listening, demonstration, imitation, practice, storytelling, and memory. Elders, parents, skilled workers, and teachers served as living sources of knowledge. Learners often learned by observing a task and then practicing it themselves. This stage is important because it shows that educational technology began with methods for preserving and communicating knowledge, not necessarily with electronic devices."
        ),
        (
            "2. ANCIENT PERIOD — WRITING SYSTEMS AND THE PRESERVATION OF KNOWLEDGE",
            "Writing systems changed education because information no longer had to depend entirely on human memory. Written symbols allowed instructions, records, stories, laws, calculations, and other knowledge to be stored and communicated across time and distance. Writing therefore became an early knowledge technology: it helped people preserve information so that later learners could read, copy, study, and build upon it."
        ),
        (
            "3. ANCIENT EGYPT — PAPYRUS AND RECORD-KEEPING",
            "Ancient Egyptians used papyrus as an important writing material. Papyrus provided a practical surface for recording information and supported administration, communication, and the preservation of knowledge. In an educational-history context, papyrus represents an important step from purely oral transmission toward recorded information. The value was not simply the material itself, but the ability to store information in a form that could be consulted later."
        ),
        (
            "4. ANCIENT GREECE AND ROME — TABLETS, WRITING, AND FORMAL LEARNING",
            "Greeks and Romans used writing surfaces such as wax tablets for writing and practice. Wax tablets could be reused, making them useful for exercises and everyday written work. Ancient education also included oral explanation, reading, writing, memorization, discussion, and instruction from teachers. These practices show how educational methods gradually combined human instruction with physical tools for recording and practicing knowledge."
        ),
        (
            "5. MEDIEVAL PERIOD — MANUSCRIPTS AND PARCHMENT",
            "During the Medieval Period, handwritten manuscripts were important resources for preserving and transmitting knowledge. Parchment provided a durable writing material, while scribes copied texts by hand. Because copying required substantial time and labor, books were comparatively scarce and expensive. Manuscripts therefore played a major role in preserving educational, religious, philosophical, scientific, and literary knowledge, even though access to books was limited compared with later periods."
        ),
        (
            "6. MEDIEVAL UNIVERSITIES — LECTURES, DISCUSSION, AND SCHOLARSHIP",
            "Medieval universities helped organize higher learning and scholarship. Teaching commonly involved lectures, reading, discussion, questioning, and debate. The important development was not only the existence of books, but the organization of people and knowledge into institutions where learning could be taught systematically. Tools such as the abacus also supported mathematical work. Education remained strongly dependent on teachers, texts, memory, reasoning, and direct interaction."
        ),
        (
            "7. PRINTING REVOLUTION — GUTENBERG AND MOVABLE TYPE",
            "Johannes Gutenberg is associated with movable-type printing in Europe during the 15th century. The printing press made reproduction of written material faster and more scalable than hand copying. Instead of every copy requiring a scribe to reproduce the entire text manually, movable type allowed pages to be reproduced in larger quantities. This changed the economics and distribution of information and became one of the most influential developments in the history of educational technology."
        ),
        (
            "8. PRINTED EDUCATION — BOOKS, TEXTBOOKS, AND LITERACY",
            "As printed material became more available, books could reach more readers. Textbooks and other educational resources became easier to reproduce and distribute. Printing did not instantly make education universal, and older methods continued to exist, but it expanded the potential scale of reading and information access. The broader lesson is that educational technology can increase the reach of knowledge without automatically eliminating teachers or traditional learning methods."
        ),
        (
            "9. EARLY MODERN EDUCATION — COMENIUS AND ORGANIZED INSTRUCTION",
            "John Amos Comenius promoted organized instruction and emphasized the value of illustrations and structured educational materials. Visual explanations could help learners connect words with ideas and objects. This period is important because educational technology was increasingly considered not only as a way to store information, but also as a way to present information more effectively. The organization of lessons, textbooks, illustrations, and classroom activities became part of the technology of teaching."
        ),
        (
            "10. 19TH CENTURY — MASS EDUCATION AND CLASSROOM TECHNOLOGY",
            "Industrialization and the expansion of public education increased the need to teach larger groups of students in organized classrooms. Blackboards and chalk allowed one teacher to display information to many learners at once. School slates allowed repeated writing and arithmetic practice without consuming large amounts of paper. Maps and globes supported geography, while pencils and mass-produced paper made everyday classroom work more practical. Educational technology increasingly supported the needs of mass schooling."
        ),
        (
            "11. LATE 19TH–EARLY 20TH CENTURY — FILM AND VISUAL EDUCATION",
            "Educational films introduced another way to present information. Moving images could show processes, places, demonstrations, and events that were difficult to reproduce through ordinary text alone. Film therefore expanded visual learning and gave teachers another medium for explaining concepts. It also continued the larger historical trend of adding new ways to communicate knowledge rather than simply eliminating earlier methods such as books, writing, and classroom instruction."
        ),
        (
            "12. EARLY–MID 20TH CENTURY — RADIO AND DISTANCE EDUCATION",
            "Radio allowed educational programs to travel beyond the physical classroom. A lesson or educational broadcast could reach people who were not sitting in the same room as the teacher or presenter. This helped develop distance and mass education through electronic communication. Radio demonstrates an important transition: educational technology was increasingly able to distribute instruction across geographic distances rather than requiring every learner to be physically present in one classroom."
        ),
        (
            "13. 1930S–1950S AND BEYOND — EDUCATIONAL TELEVISION",
            "Television combined moving images and sound and allowed educational programs to reach large audiences. Educational television could demonstrate experiments, explain concepts, show places, and present lessons through a richer audiovisual format than radio alone. It became another example of mass and distance education. Television did not remove the need for teachers; instead, it provided an additional channel through which educational content could be delivered."
        ),
        (
            "14. 1960S–1970S — COMPUTERS ENTER EDUCATION",
            "Computers began entering educational settings during the 1960s and 1970s. This introduced a new possibility: the learner could interact directly with a digital system rather than only receiving information from a printed page, broadcast, or teacher demonstration. Computer-Assisted Instruction, or CAI, could present exercises and questions and provide immediate feedback. This was an important shift toward interactive educational technology."
        ),
        (
            "15. PLATO — NETWORKED COMPUTER-BASED LEARNING",
            "PLATO demonstrated the potential of networked computer-based learning. It showed that computers could support educational experiences in which learners interacted with digital instructional materials and, in networked environments, connected learning could extend beyond a single standalone machine. PLATO is significant because it helped illustrate ideas that later became important in computer networking, digital instruction, and online learning."
        ),
        (
            "16. 1980S–1990S — PERSONAL COMPUTERS AND EDUCATIONAL SOFTWARE",
            "As personal computers became increasingly common, computing moved closer to individual learners and classrooms. Educational software could support areas such as mathematics, science, language, typing, practice exercises, and other learning activities. The computer became a flexible educational tool rather than a technology found only in specialized environments. This period helped establish the personal computer as part of the broader educational environment."
        ),
        (
            "17. 1990S — WORLD WIDE WEB AND DIGITAL INFORMATION ACCESS",
            "The World Wide Web dramatically changed access to linked information. Students could use computers to research topics, communicate, create documents, and explore information from many sources. The Web changed educational technology from primarily local computer use toward a connected information environment. Access to knowledge increasingly depended on networks and online resources rather than only on materials physically stored in a classroom or library."
        ),
        (
            "18. 2000S — BROADBAND, ONLINE LEARNING, AND LMS PLATFORMS",
            "Broadband Internet made online learning more practical by supporting faster access to richer digital content. Learning Management Systems, or LMS platforms, could organize course materials, distribute assignments, collect student work, administer quizzes, and support communication. Educational websites and online videos also expanded. This period strengthened the idea that a course could have a digital environment that complements or extends the physical classroom."
        ),
        (
            "19. 2010S — SMARTPHONES, TABLETS, CLOUD, AND E-BOOKS",
            "Smartphones and tablets made educational resources more portable. Learners could access digital materials from devices that were smaller and easier to carry than traditional computers. Cloud computing allowed files and applications to be accessed across devices, while e-books provided another digital form of reading. Educational technology therefore became increasingly mobile, connected, and available outside traditional classroom hours."
        ),
        (
            "20. 2010S — MOOCs, VIDEO PLATFORMS, AND ON-DEMAND LEARNING",
            "Massive Open Online Courses, or MOOCs, expanded access to courses from universities and organizations. Video platforms and educational websites supported on-demand learning, allowing learners to review material when convenient rather than relying only on a live classroom schedule. Digital collaboration tools also made it easier for groups to work together remotely. These developments strengthened the idea of learning as something that can occur across locations and schedules."
        ),
        (
            "21. 2020S — REMOTE AND SYNCHRONOUS ONLINE LEARNING",
            "The COVID-19 pandemic greatly accelerated the adoption of remote learning. Schools and universities increasingly relied on digital platforms, learning-management systems, online resources, and video-conferencing tools. Synchronous online learning allowed teachers and learners to interact at the same time even when they were physically separated. The period demonstrated both the usefulness of digital education and the importance of communication, teaching support, access, and reliable technology."
        ),
        (
            "22. 2020S–2026 — ARTIFICIAL INTELLIGENCE IN EDUCATION",
            "Artificial intelligence is becoming an increasingly visible part of modern educational technology. AI can assist with tutoring, feedback, translation, learning-material generation, and other educational tasks. It can also support more individualized interactions with learners. However, AI should be understood as a tool within an educational system rather than automatically as a replacement for teachers. Human guidance, judgment, explanation, and support remain important parts of learning."
        ),
        (
            "23. 2020S–2026 — VR, AR, AND IMMERSIVE LEARNING",
            "Virtual Reality, or VR, can create simulated environments in which learners experience digital spaces more immersively. Augmented Reality, or AR, can add digital information to the physical world. These technologies can provide experiences that are difficult to reproduce with ordinary text or two-dimensional images. Their educational value depends on how well the experience supports a learning objective rather than simply on how advanced the technology looks."
        ),
        (
            "24. 2020S–2026 — ADAPTIVE LEARNING AND LEARNING ANALYTICS",
            "Adaptive-learning systems can adjust learning activities based on learner performance. Learning analytics can help educators examine learning-related data and identify patterns that may inform teaching or support. These technologies represent a shift toward educational systems that can respond to information about the learner. They also raise the importance of responsible use of data, appropriate interpretation, and keeping educational decisions connected to real learning needs."
        ),
        (
            "25. THE BIG PICTURE — FROM PRESERVING KNOWLEDGE TO INTERACTING WITH IT",
            "The evolution of educational technology can be understood as a long progression in how people preserve, communicate, organize, access, and interact with knowledge. Oral teaching emphasized human memory and direct communication. Writing preserved information. Manuscripts protected knowledge through hand copying. Printing expanded reproduction. Classroom technologies supported mass instruction. Film, radio, and television extended learning through broadcast media. Computers introduced interaction, the Internet connected information, mobile and cloud technologies increased portability, and modern AI, VR, AR, adaptive learning, and analytics are creating new forms of interaction and personalization. The overall pattern is not simply replacement: old and new technologies often work together, while teachers continue to guide learning."
        )
    ]

    content_x = 150
    content_width = 865
    content_top = 145
    content_bottom = 620

    # First calculate the full content height so scrolling has a real limit.
    y_test = 0
    for section_title, description in study_sections:
        title_lines = max(1, math.ceil(FONT_MEDIUM.size(section_title)[0] / content_width))
        desc_words = description.split()
        current = ""
        desc_lines = 0
        for word in desc_words:
            test = (current + " " + word).strip()
            if FONT.size(test)[0] <= content_width:
                current = test
            else:
                desc_lines += 1
                current = word
        if current:
            desc_lines += 1
        y_test += title_lines * (FONT_MEDIUM.get_height() + 4)
        y_test += desc_lines * (FONT.get_height() + 4)
        y_test += 28

    study_max_scroll = max(0, y_test - (content_bottom - content_top))

    # Clip content so it stays inside the study window.
    old_clip = screen.get_clip()
    screen.set_clip(pygame.Rect(box.x + 20, content_top, box.width - 40,
                                content_bottom - content_top))

    y = content_top - study_scroll

    for section_title, description in study_sections:
        # Draw section title with wrapping.
        title_lines = []
        current = ""
        for word in section_title.split():
            test = (current + " " + word).strip()
            if FONT_MEDIUM.size(test)[0] <= content_width:
                current = test
            else:
                if current:
                    title_lines.append(current)
                current = word
        if current:
            title_lines.append(current)

        for line in title_lines:
            surf = FONT_MEDIUM.render(line, True, (128, 62, 87))
            screen.blit(surf, (content_x, y))
            y += FONT_MEDIUM.get_height() + 4

        # Description.
        words = description.split()
        current = ""
        for word in words:
            test = (current + " " + word).strip()
            if FONT.size(test)[0] <= content_width:
                current = test
            else:
                surf = FONT.render(current, True, (55, 60, 68))
                screen.blit(surf, (content_x, y))
                y += FONT.get_height() + 4
                current = word

        if current:
            surf = FONT.render(current, True, (55, 60, 68))
            screen.blit(surf, (content_x, y))
            y += FONT.get_height() + 4

        y += 28

    screen.set_clip(old_clip)

    # Scroll indicator / scrollbar.
    track = pygame.Rect(1060, content_top, 10, content_bottom - content_top)
    pygame.draw.rect(screen, (215, 222, 230), track, border_radius=5)

    if study_max_scroll > 0:
        visible_ratio = (content_bottom - content_top) / (
            (content_bottom - content_top) + study_max_scroll
        )
        thumb_h = max(45, int(track.height * visible_ratio))
        travel = track.height - thumb_h
        thumb_y = track.y + int(
            travel * (study_scroll / study_max_scroll)
        )
    else:
        thumb_h = track.height
        thumb_y = track.y

    pygame.draw.rect(
        screen, (90, 120, 145),
        (track.x, thumb_y, track.width, thumb_h),
        border_radius=5
    )

    # Scroll hint.
    if study_max_scroll > 0:
        hint = FONT_SMALL.render(
            "Mouse wheel / ↑ ↓ to scroll",
            True, (80, 90, 100)
        )
        screen.blit(hint, hint.get_rect(center=(600, 628)))

    draw_button(study_close_button, "BACK TO HOME", YELLOW)



def draw_home():
    draw_gradient_background((220,240,252),(175,205,225))
    # Decorative circles
    pygame.draw.circle(screen,(255,255,255),(160,120),80)
    pygame.draw.circle(screen,(225,240,250),(1040,620),110)

    title=FONT_TITLE.render("TECHNOLOGY QUEST",True,(35,60,82))
    screen.blit(title,title.get_rect(center=(600,180)))
    subtitle=FONT_LARGE.render("EVOLUTION OF EDUCATIONAL TECHNOLOGY",True,(67,77,88))
    screen.blit(subtitle,subtitle.get_rect(center=(600,235)))

    play=pygame.Rect(410,330,380,82)
    draw_button(play,"START QUEST",YELLOW,FONT_LARGE)

    info=FONT_MEDIUM.render("Learn • Answer • Climb • Reach Tile 100",True,(55,70,85))
    screen.blit(info,info.get_rect(center=(600,450)))

    # Three clear icons on the home page too.
    y=545
    for x,kind,label in ((445,'help','HOW TO PLAY'),(600,'difficulty','DIFFICULTY'),(755,'study','STUDY AREA')):
        r=pygame.Rect(x-30,y-30,60,60)
        draw_nav_icon(r,kind,label,pygame.mouse.get_pos())


def draw_difficulty():
    draw_gradient_background((235,244,250),(188,211,226))
    # subtle horizon / glassy glow
    pygame.draw.circle(screen,(255,255,255),(600,82),72)
    pygame.draw.circle(screen,(221,235,245),(600,82),54)

    title=FONT_TITLE.render("TECHNOLOGY QUEST",True,(35,60,82))
    screen.blit(title,title.get_rect(center=(600,74)))
    sub=FONT_MEDIUM.render("EVOLUTION OF EDUCATIONAL TECHNOLOGY",True,(67,77,88))
    screen.blit(sub,sub.get_rect(center=(600,126)))
    prompt=FONT_LARGE.render("CHOOSE YOUR DIFFICULTY",True,(39,65,89))
    screen.blit(prompt,prompt.get_rect(center=(600,177)))

    descriptions={
        "EASY":"Basic facts, definitions, people, inventions, and key dates.",
        "AVERAGE":"Connections, applications, historical impact, and cause-and-effect.",
        "HARD":"Reasoning, chronology, comparisons, interpretation, and application."
    }
    accents={"EASY":(45,125,70),"AVERAGE":(155,115,25),"HARD":(170,55,55)}
    for rect,name,c in difficulty_buttons:
        draw_card(rect,(249,251,253),(175,188,202),18)
        badge=pygame.Rect(rect.x+18,rect.y+14,180,64)
        draw_button(badge,name,c)
        d=descriptions[name]
        # Description is INSIDE its card, so it never sits behind another button.
        draw_wrapped(d,FONT_SMALL,(55,62,70),rect.x+560,rect.y+27,420,3)
        pygame.draw.circle(screen,accents[name],(rect.right-28,rect.centery),7)

    footer=FONT.render("300 questions • 100 per difficulty • You can change difficulty later",True,PURPLE)
    screen.blit(footer,footer.get_rect(center=(600,625)))
    draw_home_button(home_button, pygame.mouse.get_pos())
    draw_nav_icon(mechanics_button,"help","HOW TO PLAY", pygame.mouse.get_pos())
    draw_nav_icon(change_difficulty_button,"difficulty","DIFFICULTY", pygame.mouse.get_pos())
    draw_nav_icon(study_button,"study","STUDY AREA", pygame.mouse.get_pos())


def draw_change_difficulty():
    overlay=pygame.Surface((WIDTH,HEIGHT),pygame.SRCALPHA)
    overlay.fill((8,18,30,220))
    screen.blit(overlay,(0,0))

    box=pygame.Rect(180,125,840,500)
    draw_card(box,(248,250,252),(135,155,175),22)

    title=FONT_TITLE.render("CHANGE DIFFICULTY",True,(39,65,89))
    screen.blit(title,title.get_rect(center=(600,185)))
    draw_home_button(back_button, pygame.mouse.get_pos())

    current=FONT_MEDIUM.render(
        f"Current Difficulty: {difficulty}",True,(70,75,82)
    )
    screen.blit(current,current.get_rect(center=(600,230)))

    buttons=[
        (pygame.Rect(280,275,190,70),"EASY",LIGHT_GREEN),
        (pygame.Rect(505,275,190,70),"AVERAGE",LIGHT_YELLOW),
        (pygame.Rect(730,275,190,70),"HARD",LIGHT_RED)
    ]
    for rect,name,color in buttons:
        draw_button(rect,name,color)

    close=pygame.Rect(500,510,200,55)
    draw_button(close,"CLOSE",GRAY)


def draw_answer_button(rect,letter,answer):
    draw_shadow_rect(rect,12,3,(0,0,0,45))
    pygame.draw.rect(screen,(247,249,251),rect,border_radius=12)
    pygame.draw.rect(screen,(165,175,188),rect,2,border_radius=12)

    badge=pygame.Rect(rect.x+10,rect.y+10,48,rect.height-20)
    pygame.draw.rect(screen,(48,78,105),badge,border_radius=9)
    s=FONT_MEDIUM.render(letter,True,WHITE)
    screen.blit(s,s.get_rect(center=badge.center))

    # smaller font + wrapping guarantees long choices remain readable
    words=answer.split()
    lines=[]
    line=""
    max_width=rect.width-85
    for word in words:
        test=(line+" "+word).strip()
        if FONT_SMALL.size(test)[0] <= max_width:
            line=test
        else:
            if line: lines.append(line)
            line=word
    if line: lines.append(line)

    total=len(lines)*FONT_SMALL.get_height()+max(0,len(lines)-1)*3
    yy=rect.centery-total//2
    for line in lines:
        s=FONT_SMALL.render(line,True,(40,45,52))
        screen.blit(s,s.get_rect(centerx=rect.x+82+max_width//2,y=yy))
        yy+=FONT_SMALL.get_height()+3


def draw_top_navigation():
    """Draw the BACK + three horizontal navigation icons in the upper-left."""
    mouse_pos = pygame.mouse.get_pos()
    draw_home_button(back_button, mouse_pos)
    draw_nav_icon(mechanics_button, "help", "HOW TO PLAY", mouse_pos)
    draw_nav_icon(change_difficulty_button, "difficulty", "DIFFICULTY", mouse_pos)
    draw_nav_icon(study_button, "study", "STUDY AREA", mouse_pos)


def draw_question():
    draw_gradient_background((247,249,252),(225,232,240))

    title=FONT_TITLE.render(f"{difficulty} • QUESTION",True,(39,65,89))
    screen.blit(title,title.get_rect(center=(600,52)))

    meta=FONT_MEDIUM.render(
        f"Target Tile {target_position}   •   Dice {dice_value}",
        True,(70,110,145)
    )
    screen.blit(meta,meta.get_rect(center=(600,100)))

    data=DIFFICULTY_QUESTIONS[difficulty][question_order[question_index]]

    box=pygame.Rect(70,135,1060,220)
    draw_card(box,(250,252,254),(175,188,202),18)
    pygame.draw.rect(screen,(48,78,105),(70,135,8,220),border_radius=4)

    draw_wrapped(data["question"],FONT_MEDIUM,(40,45,52),600,180,940,6)

    for letter,rect in zip("ABCD",answer_buttons):
        draw_answer_button(rect,letter,data["choices"][letter])

    draw_top_navigation()


def draw_result():
    draw_gradient_background((246,249,252),(220,229,238))
    good=answer_correct
    title=FONT_TITLE.render("CORRECT!" if good else "INCORRECT!",True,
                            (52,145,75) if good else (190,62,62))
    screen.blit(title,title.get_rect(center=(600,170)))

    card=pygame.Rect(180,235,840,190)
    draw_card(card,WHITE,(185,195,205),18)
    draw_wrapped(result_message,FONT_MEDIUM,(50,55,62),600,270,740,7)
    draw_button(continue_button,"NEXT TURN",YELLOW)
    draw_top_navigation()


def draw_special():
    draw_gradient_background((250,248,238),(232,222,190))
    title=FONT_TITLE.render("SPECIAL TILE!",True,(128,90,155))
    screen.blit(title,title.get_rect(center=(600,170)))
    card=pygame.Rect(180,235,840,190)
    draw_card(card,WHITE,(205,190,130),18)
    draw_wrapped(result_message,FONT_MEDIUM,(50,55,62),600,270,740,7)
    draw_button(continue_button,"CONTINUE",YELLOW)
    draw_top_navigation()


def draw_game_over():
    draw_gradient_background((236,245,250),(197,216,232))

    winner="RABBIT" if current_player==1 else "FROG"
    col=RABBIT_DARK if current_player==1 else FROG_DARK

    title=FONT_TITLE.render(winner+" WINS!",True,col)
    screen.blit(title,title.get_rect(center=(600,170)))

    subtitle=FONT_LARGE.render("TECHNOLOGY QUEST CHAMPION!",True,(45,50,58))
    screen.blit(subtitle,subtitle.get_rect(center=(600,240)))

    card=pygame.Rect(350,290,500,130)
    draw_card(card,WHITE,(180,190,200),18)
    screen.blit(FONT_MEDIUM.render(f"Rabbit Score: {rabbit_score}",True,RABBIT_DARK),(390,315))
    screen.blit(FONT_MEDIUM.render(f"Frog Score: {frog_score}",True,FROG_DARK),(390,360))

    draw_button(restart_button,"PLAY AGAIN",YELLOW)
    draw_top_navigation()

def reset_game():
    global rabbit_position,frog_position,rabbit_score,frog_score,rabbit_correct,frog_correct
    global current_player,dice_value,target_position,game_state,result_message,answer_correct
    global difficulty,question_order,question_index,movement_progress,movement_from,movement_to
    rabbit_position=frog_position=1; rabbit_score=frog_score=0
    rabbit_correct=frog_correct=0; current_player=1; dice_value=1
    target_position=1; result_message=""; answer_correct=False
    difficulty=None; question_order=[]; question_index=0
    movement_progress=0.0; movement_from=1; movement_to=1
    game_state="difficulty"

def next_turn():
    global current_player,dice_value,game_state
    current_player=2 if current_player==1 else 1
    dice_value=1; game_state="roll"

def finish_movement():
    global game_state,result_message,rabbit_position,frog_position,rabbit_score,frog_score
    p=movement_end
    if current_player==1: rabbit_position=p
    else: frog_position=p
    if p==100:
        game_state="game_over"; return
    if p in boost_tiles:
        np=boost_tiles[p]
        if current_player==1: rabbit_position=np
        else: frog_position=np
        result_message=f"Technology Boost!\\n\\nTile {p} advanced you to Tile {np}."
        game_state="special"; return
    if p in setback_tiles:
        np=setback_tiles[p]
        if current_player==1: rabbit_position=np
        else: frog_position=np
        result_message=f"Technology Setback!\\n\\nTile {p} sent you back to Tile {np}."
        game_state="special"; return
    if p in special_tiles:
        if current_player==1: rabbit_score+=1
        else: frog_score+=1
        result_message="Knowledge Tile!\\n\\nYou earned an additional point."
        game_state="special"; return
    result_message=f"You successfully moved to Tile {p}."
    game_state="result"

running=True
while running:
    dt=clock.tick(60)
    mouse=None
    wheel_delta=0

    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        elif event.type==pygame.MOUSEBUTTONDOWN and event.button==1:
            mouse=event.pos
            play_sound(click_sound)
        elif event.type==pygame.MOUSEWHEEL:
            wheel_delta += event.y

    if not running:
        break

    # ---------------- STUDY AREA ----------------
    if show_study:
        if mouse is not None:
            if back_button.collidepoint(mouse) or study_close_button.collidepoint(mouse):
                show_study=False
                game_state="home"
                play_sound(click_sound)
                mouse=None
        study_scroll -= wheel_delta * 45
        study_scroll=max(0,min(study_scroll,study_max_scroll))
        keys=pygame.key.get_pressed()
        if keys[pygame.K_DOWN] or keys[pygame.K_PAGEDOWN]: study_scroll=min(study_max_scroll,study_scroll+8)
        if keys[pygame.K_UP] or keys[pygame.K_PAGEUP]: study_scroll=max(0,study_scroll-8)
        if keys[pygame.K_HOME]: study_scroll=0
        if keys[pygame.K_END]: study_scroll=study_max_scroll
        draw_study(); pygame.display.flip(); continue

    # ---------------- HOW TO PLAY ----------------
    if show_mechanics:
        if mouse is not None and back_button.collidepoint(mouse):
            show_mechanics=False; game_state="home"; play_sound(click_sound); mouse=None
        elif mouse is not None and mechanics_close_button.collidepoint(mouse):
            show_mechanics=False; play_sound(click_sound); mouse=None
        # Render current page underneath the overlay.
        if game_state=="home": draw_home()
        elif game_state=="difficulty": draw_difficulty()
        elif game_state=="question": draw_question()
        elif game_state=="result": draw_result()
        elif game_state=="special": draw_special()
        elif game_state=="game_over": draw_game_over()
        elif game_state=="home": draw_home()
        else:
            screen.fill(WHITE); draw_board(); draw_rabbit(rabbit_position); draw_frog(frog_position); draw_panel()
        draw_mechanics(); pygame.display.flip(); continue

    # ---------------- CHANGE DIFFICULTY ----------------
    if show_change_difficulty:
        choice_buttons=[
            (pygame.Rect(280,275,190,70),"EASY",LIGHT_GREEN),
            (pygame.Rect(505,275,190,70),"AVERAGE",LIGHT_YELLOW),
            (pygame.Rect(730,275,190,70),"HARD",LIGHT_RED)
        ]
        close_button=pygame.Rect(500,510,200,55)
        if mouse is not None:
            if back_button.collidepoint(mouse):
                show_change_difficulty=False; game_state="home"; play_sound(click_sound); mouse=None
            elif close_button.collidepoint(mouse):
                show_change_difficulty=False; play_sound(click_sound); mouse=None
            else:
                for rect,name,color in choice_buttons:
                    if rect.collidepoint(mouse):
                        difficulty=name
                        question_order=list(DIFFICULTY_QUESTIONS[difficulty].keys())
                        random.shuffle(question_order); question_index=0
                        show_change_difficulty=False; play_sound(correct_sound)
                        mouse=None; break
        if game_state=="question": draw_question()
        elif game_state=="result": draw_result()
        elif game_state=="special": draw_special()
        elif game_state=="game_over": draw_game_over()
        elif game_state=="difficulty": draw_difficulty()
        else:
            screen.fill(WHITE); draw_board(); draw_rabbit(rabbit_position); draw_frog(frog_position); draw_panel()
        draw_change_difficulty(); pygame.display.flip(); continue

    # ---------------- HOME NAVIGATION ----------------
    if mouse is not None and game_state == "difficulty" and home_button.collidepoint(mouse):
        game_state = "home"; play_sound(click_sound); mouse=None; continue

    if mouse is not None and game_state == "home":
        play_button = pygame.Rect(410,330,380,82)
        if play_button.collidepoint(mouse):
            game_state = "difficulty"; play_sound(click_sound); mouse=None; continue
        # Home-page icon shortcuts
        if pygame.Rect(415,515,60,60).collidepoint(mouse):
            show_mechanics=True; play_sound(click_sound); mouse=None; continue
        if pygame.Rect(570,515,60,60).collidepoint(mouse):
            game_state="difficulty"; play_sound(click_sound); mouse=None; continue
        if pygame.Rect(725,515,60,60).collidepoint(mouse):
            show_study=True; study_scroll=0; play_sound(click_sound); mouse=None; continue

    # BACK button: go back only one level instead of jumping straight home.
    if mouse is not None and home_button.collidepoint(mouse):
        # Close an open panel first and return to the screen underneath it.
        if show_mechanics:
            show_mechanics=False
        elif show_change_difficulty:
            show_change_difficulty=False
        elif show_study:
            show_study=False
        elif game_state in ("question", "result", "special", "game_over", "roll"):
            # Gameplay was entered from the difficulty screen.
            game_state="difficulty"
        elif game_state == "difficulty":
            # Difficulty was entered from the real title/home page.
            game_state="home"
        play_sound(click_sound)
        mouse=None
        continue

    # ---------------- TOP NAVIGATION ----------------
    if mouse is not None and mechanics_button.collidepoint(mouse):
        show_mechanics=True; play_sound(click_sound); mouse=None; continue
    if mouse is not None and game_state!="difficulty" and change_difficulty_button.collidepoint(mouse):
        show_change_difficulty=True; play_sound(click_sound); mouse=None; continue
    if mouse is not None and study_button.collidepoint(mouse):
        show_study=True; study_scroll=0; play_sound(click_sound); mouse=None; continue

    # ---------------- GAME STATES ----------------
    if game_state=="difficulty":
        if mouse is not None and study_button.collidepoint(mouse):
            show_study=True; study_scroll=0; mouse=None
        for rect,name,c in difficulty_buttons:
            if mouse is not None and rect.collidepoint(mouse):
                difficulty=name
                question_order=list(DIFFICULTY_QUESTIONS[difficulty].keys())
                random.shuffle(question_order); question_index=0
                game_state="roll"; play_sound(correct_sound); mouse=None; break

    elif game_state=="roll":
        if mouse is not None and roll_button.collidepoint(mouse):
            dice_value=random.randint(1,6); play_sound(dice_sound)
            current_position=rabbit_position if current_player==1 else frog_position
            target_position=current_position+dice_value
            if target_position>100:
                result_message=(f"You rolled {dice_value}.\n\nYou are on Tile {current_position}.\n\n"
                                f"You cannot move beyond Tile 100, so you remain there.")
                answer_correct=False; game_state="result"
            else:
                game_state="question"

    elif game_state=="question":
        if mouse is not None:
            selected=None
            for letter,rect in zip("ABCD",answer_buttons):
                if rect.collidepoint(mouse): selected=letter; break
            if selected:
                data=DIFFICULTY_QUESTIONS[difficulty][question_order[question_index]]
                correct=data["answer"]
                if selected==correct:
                    answer_correct=True; play_sound(correct_sound)
                    if current_player==1:
                        rabbit_correct+=1; rabbit_score+=2; movement_start=rabbit_position
                    else:
                        frog_correct+=1; frog_score+=2; movement_start=frog_position
                    movement_end=target_position
                    movement_from=movement_start; movement_to=movement_start
                    movement_progress=0.0
                    game_state="moving"
                else:
                    answer_correct=False; play_sound(wrong_sound)
                    result_message=(f"Wrong answer!\n\nCorrect answer: {correct}. {data['choices'][correct]}\n\nYou do not move.")
                    game_state="result"

    elif game_state in ("result","special"):
        if mouse is not None and continue_button.collidepoint(mouse):
            question_index=(question_index+1)%100; next_turn(); play_sound(click_sound)

    elif game_state=="game_over":
        if mouse is not None and restart_button.collidepoint(mouse):
            reset_game(); play_sound(click_sound)

    # ---------------- SMOOTH PLAYER MOVEMENT ----------------
    if game_state=="moving":
        movement_progress += dt/180.0
        if movement_progress>=1.0:
            movement_progress=0.0
            if current_player==1:
                rabbit_position=movement_to
            else:
                frog_position=movement_to
            if movement_to < movement_end:
                movement_from=movement_to
                movement_to=movement_to+1
                play_sound(move_sound)
            else:
                finish_movement()

    # ---------------- DRAW ----------------
    if game_state=="home":
        draw_home()
    elif game_state=="difficulty":
        draw_difficulty()
    elif game_state=="question":
        draw_question()
    elif game_state=="result":
        draw_result()
    elif game_state=="special":
        draw_special()
    elif game_state=="game_over":
        draw_game_over()
    else:
        screen.fill(WHITE); draw_board()
        # Interpolate between tiles while moving for a smooth transition.
        rp=rabbit_position; fp=frog_position
        if game_state=="moving":
            a=tile_position(movement_from); b=tile_position(movement_to)
            px=a[0]+(b[0]-a[0])*movement_progress
            py=a[1]+(b[1]-a[1])*movement_progress
            if current_player==1: _draw_rabbit_at(px,py)
            else: _draw_rabbit_at(*tile_position(rp))
            if current_player==2: _draw_frog_at(px,py)
            else: _draw_frog_at(*tile_position(fp))
        else:
            draw_rabbit(rp); draw_frog(fp)
        draw_panel()
        draw_top_navigation()
        if game_state in ("roll","moving"):
            draw_button(roll_button,"ROLL DICE" if game_state=="roll" else "MOVING...",YELLOW)

    pygame.display.flip()

pygame.quit()
sys.exit()