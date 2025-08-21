# Multilayer Perceptron Neural Network 

This is a framework for MLP written in pure Python. Numpy was the only external library used in the project.

### Features
- The Netowork contains input, hidden and output layers
- Training is achieved using backpropagation
- The activation function used is sigmoid
- All the training progress is displayed in the console

### Example

```
net = nn.NeuralNetwork([784, 16, 16, 10])

iters = 10000
sample = 7

train_inputs = np.loadtxt('train_data/train_X.csv', delimiter = ',')
train_answers = np.loadtxt('train_data/train_Y.csv', delimiter = ',')

for i in range(iters):
    for (inputs, answers), j in zip(r.sample(list(zip(train_inputs, train_answers)), sample), range(sample)):
        net.provideTest(inputs, answers)

    net.backProp()
```