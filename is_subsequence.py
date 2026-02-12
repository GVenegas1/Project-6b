#Author:Gabriel Venegas
#Github:GVenegas1
#Feb 11, 2026
#Description: Match the two strings,you "cross off" the letter from your target. If they don't match,
            #you just skip that letter in the big word and keep looking. You win if you
            #cross off" every letter in your target before the big word runs out of letters.


def is_subsequence(small_word, big_word):
    #If small_word is empty, we found everything!
    if len(small_word) == 0:
        return True

    #If big_word is empty but small_word isn't, we failed.
    if len(big_word) == 0:
        return False

    #Check the first letters of each
    if small_word[0] == big_word[0]:
        #If they match!Cut the first letter off both and keep looking.
        return is_subsequence(small_word[1:], big_word[1:])
    else:
        #If there is no match. Skip the current letter of big_word and try the next one.
        return is_subsequence(small_word, big_word[1:])


