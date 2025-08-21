# Source - https://www.youtube.com/watch?v=L_PByyJ9g-I. I built this project when I was 16.
import numpy as np

class Layer:
        inputs = np.array([])
        outputs = np.array([])
        weights = np.array([])
        weightsDelta = np.array([])
        gamma = np.array([])
        error = np.array([])
        l = 0.1

        def __init__(self, inputsCount, outputsCount):
            self.inputsCount = inputsCount
            self.outputsCount = outputsCount
            self.weights = 0.1 * np.random.randn(inputsCount, outputsCount)
            self.weightsDelta = np.zeros((inputsCount, outputsCount))
            self.gamma = np.zeros((outputsCount))
            self.error = np.zeros((outputsCount))
        
        def activation(self, x):
            return 1 / (1 + np.exp(-x))

        def actDev(self, x):
            return self.activation(x) * (1 - self.activation(x))

        def forward(self, inputs):
            self.inputs = np.array(inputs)
            self.outputs = self.activation(np.dot(inputs, self.weights))

        def updateWeights(self):
            self.weights -= self.weightsDelta * self.l

        def backPropOutput(self, answers):
            self.error = self.outputs - np.array(answers)
            self.gamma = self.error * self.actDev(self.outputs)

            self.weightsDelta = np.outer(self.inputs, self.gamma) # Внешнее произведение векторов
        
        def backPropHidden(self, gammaForward, weightsForward):
            for o in range(len(self.outputs)):
                self.gamma[o] = np.dot(gammaForward, weightsForward[o]) * self.actDev(self.outputs[o])
            self.weightsDelta = np.outer(self.inputs, self.gamma)
        
        def printData(self):
            print(f'Inputs count: {self.inputsCount}')
            print(f'Outputs count: {self.outputsCount}')
            print(f'Inputs: {self.inputs}')
            print(f'Outputs: {self.outputs}')
            print(f'Weights count: {self.weights.size}')
            print(f'Gamma: {self.gamma}')


class NeuralNetwork:
    
    neurons = []
    layers = []

    def __init__(self, neurons):
        self.neurons = [n for n in neurons]

        self.layers = [Layer(i, o) for i, o in zip(neurons, neurons[1:])]
    
    def forward(self, inputs):
        self.layers[0].forward(inputs)

        for l1, l2 in zip(self.layers, self.layers[1:]):
            l2.forward(l1.outputs)
        
        return self.layers[-1].outputs
    
    def backProp(self, answers):
        for i in reversed(range(len(self.layers))):
            if (i == len(self.layers) - 1):
                self.layers[i].backPropOutput(answers)
            else:
                self.layers[i].backPropHidden(self.layers[i + 1].gamma, self.layers[i + 1].weights)
        for l in self.layers:
            l.updateWeights()
    
    def output(self):
        return self.layers[-1].outputs


