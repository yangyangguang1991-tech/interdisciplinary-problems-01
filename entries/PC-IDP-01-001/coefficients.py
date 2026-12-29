"""Use translations and the truncated generating series to check the counts."""
from pathlib import Path


def profiles(total, step=1):
    if step > total:
        if total == 0:
            yield ()
        return
    for j in range(total//step+1):
        for more in profiles(total-j*step, step*2):
            yield (step*(1+2*j),)+more


def stable(limit):
    answer = [0]*(limit+1)
    for c in range(0,limit+1,2):
        for words in profiles(c//2):
            # All omitted valuation positions are binary. Include those below c.
            low = {0}
            for i in range(c.bit_length()):
                x = words[i] if i < len(words) else 1 << i
                low.update({v+x for v in low if v+x < c})
            remaining = limit-c
            shifts = [s for s in range(remaining+1)
                      if all(x+s >= c or x+s in low for x in low)]
            coefficients = {0:1}
            power = 1
            while power <= remaining:
                new = {}
                for k, value in coefficients.items():
                    for s in shifts:
                        target = k+power*s
                        if target > remaining:
                            break
                        new[target] = new.get(target,0)+value
                coefficients = new
                power *= 2
            for k, value in coefficients.items():
                answer[c+k] += value
    return answer


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Keep assertions enabled')
    values = stable(128)
    here = Path(__file__).resolve().parent
    source = (here/'pointwise.txt').read_text('utf-8').splitlines()
    low, = [line.split()[2:] for line in source if line.startswith('Dimension 10 ')]
    high = (here/'injection.txt').read_text('utf-8').splitlines()
    entries = low + [v for k,line in enumerate(high) if line.startswith('Stable counts from ')
                     for v in high[k+1].split()]
    assert values == list(map(int,entries))
    print('Independent product coefficients for excesses 0 through 128')
    for i in range(0,len(values),10):
        print(i,*values[i:i+10])
    print('All 129 coefficients agree')
