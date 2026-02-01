import os
import random
import re
import sys

DAMPING = 0.85
SAMPLES = 10000

# to run: python -u pagerank.py corpus0 / 1 / 2 
def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python pagerank.py corpus")
    corpus = crawl(sys.argv[1])
    ranks = sample_pagerank(corpus, DAMPING, SAMPLES)
    print(f"PageRank Results from Sampling (n = {SAMPLES})")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")
    ranks = iterate_pagerank(corpus, DAMPING)
    print(f"PageRank Results from Iteration")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")


def crawl(directory):
    """
    Parse a directory of HTML pages and check for links to other pages.
    Return a dictionary where each key is a page, and values are
    a list of all other pages in the corpus that are linked to by the page.
    """
    pages = dict()

    # Extract all links from HTML files
    for filename in os.listdir(directory):
        if not filename.endswith(".html"):
            continue
        with open(os.path.join(directory, filename)) as f:
            contents = f.read()
            links = re.findall(r"<a\s+(?:[^>]*?)href=\"([^\"]*)\"", contents)
            pages[filename] = set(links) - {filename}

    # Only include links to other pages in the corpus
    for filename in pages:
        pages[filename] = set(
            link for link in pages[filename]
            if link in pages
        )

    return pages


def transition_model(corpus, page, damping_factor):
    """
    Return a probability distribution over which page to visit next,
    given a current page.

    With probability `damping_factor`, choose a link at random
    linked to by `page`. With probability `1 - damping_factor`, choose
    a link at random chosen from all pages in the corpus.
    """

    links = corpus[page]
    output = {}
    if len(links) == 0:
        for key in corpus:
            output[key] = 1/len(corpus)
    else:
        for key in corpus:
            value = (1-damping_factor) / len(corpus)
            if key in links:
                value += damping_factor/ len(links)
            output[key] = round(value, 5)

    return output


def sample_pagerank(corpus, damping_factor, n):
    def generatePage(tModel):
        probDistribution = []
        total = 0
        for page in tModel:
            total += tModel[page]*n
            probDistribution.append(total)
        nextPage = random.randint(0, int(total))
        
        for threshhold in probDistribution:
            if nextPage > threshhold:
                continue

            nextPage = list(tModel.keys())[probDistribution.index(threshhold)]
            break

        return nextPage
    
    """
    Return PageRank values for each page by sampling `n` pages
    according to transition model, starting with a page at random.

    Return a dictionary where keys are page names, and values are
    their estimated PageRank value (a value between 0 and 1). All
    PageRank values should sum to 1.
    """

    output = {key:0 for key in corpus.keys()}
    currentPage = list(corpus.keys())[random.randint(0, len(corpus)-1)]
    
    for _ in range(0, n):
        tModel = transition_model(corpus, currentPage, damping_factor)
        nextPage = generatePage(tModel)
        output[nextPage] += 1
        currentPage = nextPage

    for page in output:
        output[page] /= n

    return output


def iterate_pagerank(corpus, damping_factor):
    """
    Return PageRank values for each page by iteratively updating
    PageRank values until convergence.

    Return a dictionary where keys are page names, and values are
    their estimated PageRank value (a value between 0 and 1). All
    PageRank values should sum to 1.
    """

    def PR(page):
        pcon = ((1-damping_factor)/len(output))
        scon = 0

        i = set()
        for otherPage, links in corpus.items():
            if otherPage == page:
                continue
            for link in links:
                if link == page:
                    i.add(otherPage)
                    break
        for linkedPage in i:
            if linkedPage == page:
                continue
            scon += output[linkedPage]/len(corpus[linkedPage])

        scon *= damping_factor
        return pcon+scon

    output = {key:1/len(corpus) for key in corpus.keys()}
    iterationFlag = True 

    while iterationFlag:
        newPRS = {key:1/len(corpus) for key in corpus.keys()}
        for page in output:
            newPR = PR(page)
            diff = abs(newPR-output[page])
            if diff < 0.001:
                iterationFlag = False
            newPRS[page] = newPR
        output = newPRS

    return output


if __name__ == "__main__":
    main()
