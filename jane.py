import hashlib

def getHash(s):
    hash_object = hashlib.md5(s.encode())
    hash_hex = hash_object.hexdigest()
    return hash_hex

def stripString(s):
    return s.strip()

def hashSet(filename):
    targetHashes = set()
    with open(filename, 'r') as f:
        for line in f:
            targetHashes.add(stripString(line))
    return targetHashes

def wordLoop(targetHashes,wordFile):
    with open(wordFile, 'r') as f:
        for line in f:
            hashedWord = getHash(stripString(line))
            if hashedWord in targetHashes:
                print(f"Pass! Found matching hash: {hashedWord} for word: {stripString(line)}") 
                targetHashes.remove(hashedWord)
    return targetHashes

def crack_passwords(wordFile,hashFile):
    targetHashes = hashSet(hashFile)
    remainingHashes = wordLoop(targetHashes,wordFile)
    if remainingHashes:
        print("The following hashes were not matched:")
        for h in remainingHashes:
            print(f"Fail :( {h}")


def main():
    inputWordFile = input("Enter the word file name: ")
    inputHashFile = input("Enter the hash file name: ")
    crack_passwords(inputWordFile, inputHashFile)
    
if __name__ == "__main__":
    main()