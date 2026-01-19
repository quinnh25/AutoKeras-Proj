random.shuffle(spectrumlist)
originalSpectrum = spectrumlist
listlength = len(spectrumlist)
batchdivider1 = int(listlength / 3)
batchdivider2 = batchdivider1 * 2

# Peptides
# A R N D C Q E G H I L K M F P S T W Y V
peptidelist = ["A", "R", "N", "D", "C", "Q", "E", "G", "H", "I", "L", "K", "M", "F", "P", "S", "T", "W", "Y", "V"]

print("Batch Size:")
print(batchdivider1)

for currentPeptide in peptidelist:
    # Batch 1
    spectrumlist = originalSpectrum[:batchdivider1]

    outSpectrum = []
    for spectrum in spectrumlist:
        mzArray = spectrum["m/z array"]
        intensityArray = spectrum["intensity array"]
        mzArray = np.array(mzArray)
        intensityArray = np.array(intensityArray)
        mzArray.resize(200, refcheck=False)
        intensityArray.resize(200, refcheck=False)
        thisspectrum = [mzArray, intensityArray]

        outSpectrum.append(thisspectrum)
        
    labelList = []
    for spectrum in spectrumlist:
        ptbData = ""
        peptideSeq = spectrum['params']['title']
        peptideSeq = peptideSeq.rsplit('=')
        peptideSeq = peptideSeq[1]
        i = peptideSeq.count(currentPeptide)
        if i>0:
            i = 1
        else:
            i = 0
        labelList.append(i)
        
    output = open(currentPeptide +' - denovospectra_batch1.pkl', 'wb')
    data = [outSpectrum, labelList]
    pickle.dump(data, output)
    output.close()
    
    #Batch 2
    spectrumlist = originalSpectrum[batchdivider1:batchdivider2]

    outSpectrum = []
    for spectrum in spectrumlist:
        mzArray = spectrum["m/z array"]
        intensityArray = spectrum["intensity array"]
        mzArray = np.array(mzArray)
        intensityArray = np.array(intensityArray)
        mzArray.resize(200)
        intensityArray.resize(200)
        thisspectrum = [mzArray, intensityArray]

        outSpectrum.append(thisspectrum)
    #np.array(outSpectrum)
    
    labelList = []
    for spectrum in spectrumlist:
        ptbData = ""
        peptideSeq = spectrum['params']['title']
        peptideSeq = peptideSeq.rsplit('=')
        peptideSeq = peptideSeq[1]
        i = peptideSeq.count(currentPeptide)
        if i>0:
            i = 1
        else:
            i = 0
        labelList.append(i)
        
    output = open(currentPeptide +' - denovospectra_batch2.pkl', 'wb')
    data = [outSpectrum, labelList]
    pickle.dump(data, output)
    output.close()

    # Test Batch
    spectrumlist = originalSpectrum[batchdivider2:]
    outSpectrum = []
    for spectrum in spectrumlist:
        mzArray = spectrum["m/z array"]
        intensityArray = spectrum["intensity array"]
        mzArray = np.array(mzArray)
        intensityArray = np.array(intensityArray)
        mzArray.resize(200)
        intensityArray.resize(200)
        thisspectrum = [mzArray, intensityArray]
        outSpectrum.append(thisspectrum)
        
    labelList = []
    for spectrum in spectrumlist:
        ptbData = ""
        peptideSeq = spectrum['params']['title']
        peptideSeq = peptideSeq.rsplit('=')
        peptideSeq = peptideSeq[1]
        i = peptideSeq.count(currentPeptide)
        if i>0:
            i = 1
        else:
            i = 0
        labelList.append(i) 
        
    output = open(currentPeptide +' - denovospectra_test.pkl', 'wb')
    data = [outSpectrum, labelList]
    pickle.dump(data, output)
    output.close()    
