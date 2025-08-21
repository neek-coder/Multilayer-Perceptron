import neural_network as nn
import progress_bar as pb

class Test:
    def __init__(self, inputs, answers):
        self.inputs = inputs
        self.answers = answers

def main():
    net = nn.NeuralNetwork(neurons=[3, 25, 25, 8])

    iters = 5000
    tests = [Test(inputs=[(0 if i % 8 < 8 - i % 8 else 1) , (0 if i % 4 < 4 - i % 4 else 1), i % 2], answers=[1 if j == i else 0 for j in range(8)]) for i in range(8)]

    bar = pb.ProgressBar(
        total=iters, 
        prefix='Training network: ',
        suffix='Completed'
    )

    for i in range(iters):
        for test in tests:
            net.forward(test.inputs)
            net.backProp(test.answers)
        bar.show(i)

    print('-' * 20)
    print('Now it\'s your time to ask the network something')
    print('-' * 20)

    while True:
        inputs = []
        for i in range(net.neurons[0]):
            inp = int(input(f'Input #{i}: '))
            inputs.append(inp)
        
        net.forward(inputs=inputs)

        out = net.output()
        for o in range(len(out)):
            out[o] = round(out[o], 2)
            
        print('OUTPUTS: ' + str(out))
        print('-' * 20)


if __name__ == '__main__':
    main()