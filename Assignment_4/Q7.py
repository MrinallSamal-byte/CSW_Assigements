"""
Assignment 4 - Question 7
Given the text: L2, L3 "Random <tag>first</tag> some text <tag>second</tag> end" (a) Write a regex using a quantifier that will match from the first <tag> to the final </tag> (show what is matched). (b) Then write a regex using a quantifier so you capture each tag pair separately (show both matches).
"""

# Solution for Question 7

import re

def main():
    """Main function for Question 7"""
    print("Greedy vs Non-Greedy Quantifiers with Tags")
    print("="*60)
    
    text = "Random <tag>first</tag> some text <tag>second</tag> end"
    
    print(f"Input text:\n  \"{text}\"")
    
    # Part (a): Greedy quantifier - matches from first <tag> to final </tag>
    print("\n" + "="*60)
    print("(a) Greedy Quantifier - Match from first <tag> to final </tag>")
    print("="*60)
    
    pattern_greedy = r'<tag>.*</tag>'
    match_greedy = re.search(pattern_greedy, text)
    
    if match_greedy:
        print(f"Pattern: {pattern_greedy}")
        print(f"Matched: \"{match_greedy.group()}\"")
        print(f"Span: {match_greedy.span()}")
        print("\nExplanation: The .* is greedy, so it matches as much as possible,")
        print("capturing everything from the first <tag> to the last </tag>")
    
    # Part (b): Non-greedy quantifier - captures each tag pair separately
    print("\n" + "="*60)
    print("(b) Non-Greedy Quantifier - Capture each tag pair separately")
    print("="*60)
    
    pattern_nongreedy = r'<tag>.*?</tag>'
    matches_nongreedy = re.finditer(pattern_nongreedy, text)
    
    print(f"Pattern: {pattern_nongreedy}")
    print("\nAll matches:")
    for i, match in enumerate(matches_nongreedy, 1):
        print(f"  Match {i}: \"{match.group()}\"")
        print(f"    Span: {match.span()}")
    
    print("\nExplanation: The .*? is non-greedy (lazy), so it matches as little as")
    print("possible, capturing each <tag>...</tag> pair separately")
    
    # Additional demonstration
    print("\n" + "="*60)
    print("Comparison:")
    print("="*60)
    print(f"  Greedy (.*)    : Captures {len(re.search(pattern_greedy, text).group())} characters")
    print(f"  Non-greedy (.*?): Captures multiple smaller matches")

if __name__ == "__main__":
    main()
