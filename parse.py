import sys
from enum import Enum

def isTimestamp(line):
    line = line.split()
    return "-->" in line

def getStartAndEndTimestamp(timestamp):
    timestamp_parts = timestamp.split("-->")
    if len(timestamp_parts) != 2:
        print("Error parsing timestamp")
        sys.exit()
    start = timestamp_parts[0]
    end = timestamp_parts[1]
    return start, end

def parseSpeakerLine(line):
    line_parts = line.split(":")
    if len(line_parts) < 2:
        print("Error parsing speaker line")
        sys.exit()
    return line_parts[0], line_parts[1]


def isSpeakerLine(line):
    line = line.split(":")
    return len(line) > 0 and (line[0] == Speaker.ONE or line[0] == Speaker.TWO)

class Speaker(str, Enum):
    ONE = 'Speaker 1'
    TWO = 'Speaker 2'

def parse():
    with open(INPUT, 'r') as input_file:
        with open(OUTPUT, 'w') as output_file:
            lines = input_file.readlines()
            print("Read in a total of ", len(lines), " lines")
            curr_index = 1
            curr_speaker = None
            for idx in range(len(lines)):
                line = lines[idx]
                line_parts  = line.split()
                if not line_parts: ## blank line
                    continue
                if line_parts[0] == str(curr_index): ## zoom breaks each chunk of text with 1, 2, ...
                    output_file.write('\n')
                    curr_index+= 1
                elif isTimestamp(line):
                    start, end = getStartAndEndTimestamp(line)
                    next_line = lines[idx + 1]
                    if not isSpeakerLine(next_line):
                        print("parsing error, speaker line must come after timestamp: ", line, "received: ", next_line)
                        sys.exit()
                    
                    nextLinesSpeaker, speaker_text = parseSpeakerLine(next_line)
                    
                    if curr_speaker != nextLinesSpeaker: ## we're changing the speaker or first setting it
                        output_file.write(f'{start}\n')
                        curr_speaker = nextLinesSpeaker
                        output_file.write(next_line)
                    else: #next line is still curr speaker, so don't write timestamp or speaker label
                        output_file.write(speaker_text)
                elif isSpeakerLine(line): ## then the line was already processed in the timestamp check
                    continue
                else:
                    output_file.write(line) ## continuing a single speake block
                    
"""
Usage: python3 parse.py <filename>s
"""
if __name__ == "__main__":
    args = sys.argv
    if len(args) < 2:
        sys.exit('missing input file name')
    global INPUT
    INPUT = filename = sys.argv[1]

    base_file_name = INPUT.split(".")[0]
    global OUTPUT
    OUTPUT = f'output_{base_file_name}.txt'
    parse()